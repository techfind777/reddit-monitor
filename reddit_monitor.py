"""
Reddit Monitor - Personal AI Discussion Tracker
Monitors AI-related subreddits for relevant discussions.
"""

import praw
import time

# Configuration
SUBREDDITS = ["artificial", "LocalLLaMA", "selfhosted", "SideProject", "ChatGPT"]
KEYWORDS = ["ai agent", "self-hosted", "automation", "openclaw", "soul.md", "llm deployment"]
CHECK_INTERVAL = 3600  # 1 hour

def create_reddit_client():
    return praw.Reddit(
        client_id="YOUR_CLIENT_ID",
        client_secret="YOUR_CLIENT_SECRET",
        user_agent="reddit-monitor/1.0 by techfindda",
        username="techfindda",
        password="YOUR_PASSWORD"
    )

def monitor_subreddits(reddit):
    """Check subreddits for relevant new posts."""
    for sub_name in SUBREDDITS:
        subreddit = reddit.subreddit(sub_name)
        for post in subreddit.new(limit=25):
            title_lower = post.title.lower()
            if any(kw in title_lower for kw in KEYWORDS):
                print(f"[{sub_name}] {post.title}")
                print(f"  URL: {post.url}")
                print(f"  Comments: {post.num_comments}")
                print()

if __name__ == "__main__":
    reddit = create_reddit_client()
    print("Reddit Monitor started. Checking every hour...")
    while True:
        monitor_subreddits(reddit)
        time.sleep(CHECK_INTERVAL)
