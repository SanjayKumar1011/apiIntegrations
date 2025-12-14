import logging
from githubApi.settings_env import GITHUB_PAT, GITHUB_USERNAME, BASE_URL
import requests

logger = logging.getLogger(__name__)

class GithubService:
    def __init__(self):
        self.base_url = BASE_URL
        self.headers = {
            "Authorization": f"token {GITHUB_PAT}",
            "Accept": "application/vnd.github.v3+json"
        }
        logger.debug("Initialized GithubService with base_url=%s", self.base_url)

    def get_user_repositories(self, username=GITHUB_USERNAME):
        url = f"{self.base_url}/users/{username}/repos"
        logger.info("Fetching repositories for user=%s", username)
        response = requests.get(url, headers=self.headers)
        if response.status_code == 200:
            repos = response.json()
            logger.info("Fetched %d repositories for user=%s", len(repos), username)
            return repos
        else:
            logger.error("Failed to fetch repositories for user=%s: status=%s, response=%s", username, response.status_code, response.text)
            response.raise_for_status()

    def get_repository_issues(self, owner, repo):
        url = f"{self.base_url}/repos/{owner}/{repo}/issues"
        logger.info("Fetching issues for repo=%s/%s", owner, repo)
        response = requests.get(url, headers=self.headers)
        if response.status_code == 200:
            issues = response.json()
            logger.info("Fetched %d issues for repo=%s/%s", len(issues), owner, repo)
            return issues
        else:
            logger.error("Failed to fetch issues for repo=%s/%s: status=%s, response=%s", owner, repo, response.status_code, response.text)
            response.raise_for_status()

    def create_issue(self, owner, repo, title, body=None):
        url = f"{self.base_url}/repos/{owner}/{repo}/issues"
        payload = {
            "title": title,
            "body": body
        }
        logger.info("Creating issue in repo=%s/%s title=%s", owner, repo, title)
        response = requests.post(url, json=payload, headers=self.headers)
        if response.status_code == 201:
            issue = response.json()
            logger.info("Created issue #%s in repo=%s/%s", issue.get('number'), owner, repo)
            return issue
        else:
            logger.error("Failed to create issue in repo=%s/%s: status=%s, response=%s", owner, repo, response.status_code, response.text)
            response.raise_for_status() 

    def close_issue(self, owner, repo, issue_number):
        url = f"{self.base_url}/repos/{owner}/{repo}/issues/{issue_number}"
        payload = {
            "state": "closed"
        }
        logger.info("Closing issue #%s in repo=%s/%s", issue_number, owner, repo)
        response = requests.patch(url, json=payload, headers=self.headers)
        if response.status_code == 200:
            issue = response.json()
            logger.info("Closed issue #%s in repo=%s/%s", issue.get('number'), owner, repo)
            return issue
        else:
            logger.error("Failed to close issue #%s in repo=%s/%s: status=%s, response=%s", issue_number, owner, repo, response.status_code, response.text)
            response.raise_for_status()

    def get_pull_requests(self, owner, repo):
        url = f"{self.base_url}/repos/{owner}/{repo}/pulls"
        logger.info("Fetching pull requests for repo=%s/%s", owner, repo)
        response = requests.get(url, headers=self.headers)
        if response.status_code == 200:
            prs = response.json()
            logger.info("Fetched %d pull requests for repo=%s/%s", len(prs), owner, repo)
            return prs
        else:
            logger.error("Failed to fetch pull requests for repo=%s/%s: status=%s, response=%s", owner, repo, response.status_code, response.text)
            response.raise_for_status()
    