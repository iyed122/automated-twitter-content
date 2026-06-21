import os
import json
import random
from dotenv import load_dotenv
load_dotenv()

import tweepy
from groq import Groq
from agents import ViralContentCreators

# --- Groq / Agents setup ---
agents = ViralContentCreators()

MODEL = os.getenv('MODEL')
if not MODEL:
    raise ValueError("MODEL environment variable is not set.")

groqClient = Groq(api_key=os.getenv("GROQ_API_KEY"))

# --- Function to generate tweets ---
def generate_tweet(niche):
    """
    Generates an array of tweets for a given niche using Groq LLM.
    """
    prompt = f"Generate 5 creative and engaging tweets for the niche: '{niche}'. Return only a JSON array of strings."

    response = groqClient.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a helpful assistant for generating tweets."},
            {"role": "user", "content": prompt}
        ]
    )

    response_text = response.choices[0].message.content
    try:
        tweets = json.loads(response_text)
        # Ensure we only return strings
        tweets = [str(t).strip() for t in tweets if isinstance(t, str)]
        return tweets
    except json.JSONDecodeError:
        # fallback: try to extract array from text
        import re
        match = re.search(r'\[(.*?)\]', response_text, re.DOTALL)
        if match:
            tweets_array = '[' + match.group(1) + ']'
            try:
                tweets = json.loads(tweets_array)
                tweets = [str(t).strip() for t in tweets if isinstance(t, str)]
                return tweets
            except:
                return []
        return []

# --- Function to post tweet ---
def post_tweet(tweet):
    """
    Posts a tweet via OAuth 1.0a User Context (required for posting on X/Twitter API v2).
    """
    api_key = os.getenv('TWITTER_API_KEY')
    api_secret_key = os.getenv('TWITTER_API_SECRET_KEY')
    access_token = os.getenv('TWITTER_ACCESS_TOKEN')
    access_token_secret = os.getenv('TWITTER_ACCESS_TOKEN_SECRET')

    if not all([api_key, api_secret_key, access_token, access_token_secret]):
        raise ValueError("Twitter API keys/secrets are missing in .env")

    client = tweepy.Client(
        consumer_key=api_key,
        consumer_secret=api_secret_key,
        access_token=access_token,
        access_token_secret=access_token_secret,
        wait_on_rate_limit=True
    )

    # Convert dict to string if accidentally passed
    if isinstance(tweet, dict):
        tweet = json.dumps(tweet)

    try:
        response = client.create_tweet(text=tweet)
        print("✅ Tweet posted successfully:", tweet)
        return response
    except tweepy.TweepyException as e:
        print("❌ Error posting tweet:", e)
        return None

# --- MAIN --- 
niche = input("Enter your niche (or leave blank to post any text): ").strip()

if niche:
    tweets = generate_tweet(niche)
    if tweets:
        tweet_to_post = random.choice(tweets)
    else:
        print("No tweets generated. Using fallback text.")
        tweet_to_post = "Automated tweet via my bot!"
else:
    # Directly post anything you want
    tweet_to_post = "Automated tweet via my bot! 🚀 #Automation"

print("Posting this tweet:\n", tweet_to_post)
post_tweet(tweet_to_post)
