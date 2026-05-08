"""
File Name: Lab17_TylerCollins-2.py
Author: Tyler D. Collins
Date: 5/8/2026

Purpose:
"""

# Import Necessary modules
import requests
import plotly.express as px

class JavaScriptRepos:
    """(summary)

    Attributes:
        url (str):
        headers (dict):
        response (Response):
        response_dict (dict):
        repo_dicts (dict):
    """
    def __init__(self):
        self.url: str = "https://api.github.com/search/repositories"
        self.url += "?q=language:javascript+sort:stars+stars:>75000"

        self.headers = {"Accept": "application/vnd.github.v3+json"}

        self.response = requests.get(self.url, headers=self.headers)
        print(f"Status Code: {self.response.status_code}")
        self.response_dict: dict = self.response.json()

        print(f"Total Repo: {self.response_dict['total_count']}")
        print(f"Complete Results: {not self.response_dict['incomplete_results']}")

        self.repo_dicts: dict = self.response_dict['items']
        print(f"Repositories Returned: {len(self.repo_dicts)}")

        for repo_dict in self.repo_dicts:
            print(f"\nName: {repo_dict['name']}")
            print(f"\nOwner: {repo_dict['owner']['login']}")
            print(f"\nStars: {repo_dict['stargazers_count']}")
            print(f"\nRepository: {repo_dict['html_url']}")
            print(f"Description: {repo_dict['description']}")