"""
Day 065 - Smart Data Deduplication
src/ai_resolver.py

Queries OpenAI to confirm if candidate pairs represent the same real-world entity.
CLI entry point.
"""

import os
import sys
import json
import argparse
import pandas as pd
from pathlib import Path
import openai
from dotenv import load_dotenv

from .fuzzy_blocker import get_candidate_pairs

load_dotenv()

class AIResolver:
    def __init__(self):
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            print("Warning: OPENAI_API_KEY not configured. Running in mock resolver mode.")
            self.client = None
        else:
            self.client = openai.OpenAI(api_key=key)

    def are_duplicates(self, row1: dict, row2: dict) -> bool:
        """Asks OpenAI to evaluate whether two rows represent the exact same real-world entity."""
        if not self.client:
            # Fallback mock resolution
            return "Doe" in str(row1.get("Name", "")) and "Doe" in str(row2.get("Name", ""))
            
        system_prompt = (
            "You are an Entity Resolution Expert.\n"
            "Compare the two entity descriptions below. Determine if they represent the exact same real-world person, organization, or item.\n"
            "Return a JSON object containing exactly this structure:\n"
            "{\n"
            "  \"is_duplicate\": boolean,\n"
            "  \"confidence\": integer (0 to 100)\n"
            "}"
        )
        
        user_prompt = f"Entity A:\n{json.dumps(row1)}\n\nEntity B:\n{json.dumps(row2)}"
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.1,
                response_format={"type": "json_object"}
            )
            data = json.loads(response.choices[0].message.content.strip())
            return data.get("is_duplicate", False)
        except Exception as e:
            print(f"⚠️ OpenAI entity resolution failed: {e}")
            return False

def deduplicate_dataset(df: pd.DataFrame, key_col: str, threshold: int, survivorship: str) -> pd.DataFrame:
    """Finds candidates, calls AI resolver, and deletes duplicates based on survivorship rules."""
    candidates = get_candidate_pairs(df, key_col, threshold)
    resolver = AIResolver()
    
    indices_to_drop = set()
    
    for idx1, idx2 in candidates:
        if idx1 in indices_to_drop or idx2 in indices_to_drop:
            continue
            
        row1 = df.loc[idx1].to_dict()
        row2 = df.loc[idx2].to_dict()
        
        if resolver.are_duplicates(row1, row2):
            # Apply survivorship rule
            if survivorship == "first":
                indices_to_drop.add(idx2)
            elif survivorship == "last":
                indices_to_drop.add(idx1)
            else:
                # default: keep row with fewer NaNs
                nans1 = df.loc[idx1].isna().sum()
                nans2 = df.loc[idx2].isna().sum()
                if nans1 <= nans2:
                    indices_to_drop.add(idx2)
                else:
                    indices_to_drop.add(idx1)
                    
    return df.drop(index=list(indices_to_drop))

def main():
    parser = argparse.ArgumentParser(description="Smart Data Deduplication")
    parser.add_argument("file", type=Path, help="CSV/JSON dataset path.")
    parser.add_argument("--col", "-c", required=True, help="Column to fuzzy block candidates on (e.g. Name).")
    parser.add_argument("--threshold", "-t", type=int, default=70, help="Fuzzy blocker score threshold.")
    parser.add_argument("--survivorship", "-s", choices=["first", "last", "completeness"], default="completeness", help="Survivorship rule.")
    parser.add_argument("--output", "-o", type=Path, default=Path("deduplicated.csv"), help="Output CSV dataset.")
    
    args = parser.parse_args()
    
    if not args.file.exists():
        print(f"❌ File not found at {args.file}")
        sys.exit(1)
        
    df = pd.read_csv(args.file) if args.file.suffix.lower() == ".csv" else pd.read_json(args.file)
    
    print(f"⚙️ Running fuzzy candidate pairing blocker on column '{args.col}'...")
    clean_df = deduplicate_dataset(df, args.col, args.threshold, args.survivorship)
    
    clean_df.to_csv(args.output, index=False)
    print(f"🎉 Deduplication complete. Saved clean dataset to: {args.output}")

if __name__ == "__main__":
    main()
