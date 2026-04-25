
import os
import sys
from submit_acmoj.acmoj_client import ACMOJClient

def main():
    token = os.environ.get("ACMOJ_TOKEN")
    if not token:
        print("ACMOJ_TOKEN not found")
        return
    
    client = ACMOJClient(token)
    git_url = "https://github.com/ojbench/oj-eval-openhands-042-20260425153124.git"
    result = client.submit_git(2926, git_url)
    print(result)

if __name__ == "__main__":
    main()
