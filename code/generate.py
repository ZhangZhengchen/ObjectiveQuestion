"""Run with --dry-run first. Importing this module never calls a model."""
import argparse
import json
from pathlib import Path
from oq.generator import run

def main():
    parser=argparse.ArgumentParser(description='Generate one item per method using the published study prompts. No automatic retries or model scoring.')
    parser.add_argument('--input',required=True,type=Path)
    parser.add_argument('--method',choices=['workflow','baseline','both'],default='both')
    parser.add_argument('--output',required=True,type=Path)
    mode=parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--dry-run',action='store_true',help='Export requests without API calls')
    mode.add_argument('--execute',action='store_true',help='Send up to two potentially billable requests')
    args=parser.parse_args()
    data=json.loads(args.input.read_text(encoding='utf-8'))
    payload=data.get('payload',data)
    run(payload,['workflow','baseline'] if args.method=='both' else [args.method],args.output,args.execute)

if __name__=='__main__':main()
