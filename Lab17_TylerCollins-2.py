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
        repo_links (list):
        repo_stars (list):
        hover_texts (list):
        fig_title (str):
        fig_labels (dict):
        fig (Figure):
    """
    def __init__(self):
        self.url: str = "https://api.github.com/search/repositories"
        self.url += "?q=language:javascript+sort:stars+stars:>75000"

        self.headers = {"Accept": "application/vnd.github.v3+json"}

        self.response = requests.get(self.url, headers=self.headers)
        self.response_dict: dict = self.response.json()

        self.repo_dicts: dict = self.response_dict['items']

        # Prepare repo data for plotting
        self.process_repo_info()
        self.create_repo_plot()

        # Display plot as html file
        self.fig.show()

    def process_repo_info(self):
        """Locates the links/urls, number of stars, and descriptions of 
        each of the top JavaScript repositories on GitHub and records them in a 
        series of lists to be used for plotting/visualizing the repos
        """
        # Initialize lists for desired repo info
        self.repo_links, self.repo_stars, self.hover_texts = [],[],[]

        # Iterate through the top repos and record their info for plotting
        for repo_dict in self.repo_dicts:
            repo_name = repo_dict['name']
            repo_url = repo_dict['html_url']
            repo_link = f"<a href='{repo_url}'>{repo_name}</a>"
            self.repo_links.append(repo_link)
            self.repo_stars.append(repo_dict['stargazers_count'])
            owner = repo_dict['owner']['login']
            description = repo_dict['description']
            hover_text = f"{owner}<br>{description}"
            self.hover_texts.append(hover_text)


    def create_repo_plot(self):
        """Formats a plot of the top GitHub JavaScript repositories based on 
        the amount of stars/saves the repo has. The generated plot displays the 
        names of, links to, and hover text descriptions of each repo plotted.
        """
        # Format plot labels
        self.fig_title: str = "Most Starred JavaScript Repos on GitHub"
        self.fig_labels: dict = {'x':'Repository', 'y':'Stars'}

        # Create customized bar graph that plots repo stars
        self.fig = px.bar(x=self.repo_links, y=self.repo_stars, 
            hover_name=self.hover_texts, title=self.fig_title, 
            labels=self.fig_labels, color=self.repo_stars, 
            color_continuous_scale='tealgrn')
        
        # Alter figure coloring and font size
        self.fig.update_layout(overwrite=True, plot_bgcolor='gray',
            paper_bgcolor='lightgreen', title_font_size=30)
        self.fig.update_xaxes(overwrite=True, title_font_size=20)
        self.fig.update_yaxes(overwrite=True, title_font_size=20)



if __name__ == "__main__":
    javascript_repos = JavaScriptRepos()