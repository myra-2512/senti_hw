import sys
import time
from colorama import Fore, Style, init
from textblob import TextBlob

init(autoreset=True)

conversation_history = []
sentiment_counts = {"positive": 0, "negative": 0, "neutral": 0}


def show_processing_animation():
    """Displays a simple spy-themed loading animation."""
    frames = [
        "[*] Intercepting transmission...",
        "[*] Decrypting sentiment patterns...",
        "[*] Analyzing emotional payload...",
    ]
    for frame in frames:
        sys.stdout.write(f"\r{Fore.CYAN}{frame}")
        sys.stdout.flush()
        time.sleep(0.4)
    
    sys.stdout.write("\r" + " " * 45 + "\r")
    sys.stdout.flush()


def analyze_sentiment(text):
    """Analyzes text using TextBlob, updates trackers, and displays colored feedback."""
    show_processing_animation()

    blob = TextBlob(text)
    polarity = blob.sentiment.polarity

    if polarity > 0:
        sentiment = "Positive"
        sentiment_counts["positive"] += 1
        color = Fore.GREEN
        strength = "Strong" if polarity >= 0.5 else "Moderate"
    elif polarity < 0:
        sentiment = "Negative"
        sentiment_counts["negative"] += 1
        color = Fore.RED
        strength = "Strong" if polarity <= -0.5 else "Moderate"
    else:
        sentiment = "Neutral"
        sentiment_counts["neutral"] += 1
        color = Fore.YELLOW
        strength = "Balanced"

    # Record entry in history
    conversation_history.append(
        {"text": text, "sentiment": sentiment, "polarity": polarity, "color": color}
    )

    # Display visual feedback
    print(f"{color}[AGENT REPORT] Sentiment: {sentiment} ({strength})")
    print(f"{color}               Polarity Score: {polarity:.2f}\n")


def execute_command(command):
    """Handles built-in commands: summary, reset, history, and help."""
    cmd = command.lower().strip()

    if cmd == "summary":
        print(f"\n{Fore.CYAN}--- CURRENT SENTIMENT SUMMARY ---")
        print(f"{Fore.GREEN}Positive messages: {sentiment_counts['positive']}")
        print(f"{Fore.RED}Negative messages: {sentiment_counts['negative']}")
        print(f"{Fore.YELLOW}Neutral messages:  {sentiment_counts['neutral']}")
        print(f"{Fore.CYAN}---------------------------------\n")

    elif cmd == "reset":
        conversation_history.clear()
        sentiment_counts["positive"] = 0
        sentiment_counts["negative"] = 0
        sentiment_counts["neutral"] = 0
        print(f"\n{Fore.MAGENTA}[SYSTEM] All history and sentiment counters have been reset.\n")

    elif cmd == "history":
        print(f"\n{Fore.CYAN}--- MESSAGE HISTORY ---")
        if not conversation_history:
            print(f"{Fore.WHITE}No messages analyzed yet.")
        else:
            for idx, entry in enumerate(conversation_history, start=1):
                c = entry["color"]
                print(
                    f"{idx}. \"{entry['text']}\" -> "
                    f"{c}{entry['sentiment']} (Polarity: {entry['polarity']:.2f})"
                )
        print(f"{Fore.CYAN}-----------------------\n")

    elif cmd == "help":
        print(f"\n{Fore.CYAN}--- AVAILABLE COMMANDS ---")
        print(f"{Fore.WHITE}summary : Displays the sentiment analysis summary.")
        print(f"{Fore.WHITE}reset   : Resets all stored data (history & counters).")
        print(f"{Fore.WHITE}history : Displays all previous messages and analyses.")
        print(f"{Fore.WHITE}help    : Lists available commands.")
        print(f"{Fore.WHITE}exit    : Ends the chat and generates a final report.")
        print(f"{Fore.CYAN}--------------------------\n")


def get_valid_name():
    """Prompts the user for their name until only alphabetic characters are entered."""
    while True:
        name = input(f"{Fore.CYAN}Enter your Agent Codename (letters only): ").strip()
        if name.isalpha():
            return name
        print(f"{Fore.RED}[ERROR] Invalid codename. Please use alphabetic characters only.\n")


def main():
    """Main chatbot execution loop."""
    print(f"{Fore.CYAN}{Style.BRIGHT}=== SECURE SENTIMENT SPY-BOT INITIALIZED ===\n")
    user_name = get_valid_name()

    print(f"\n{Fore.GREEN}Welcome, Agent {user_name}!")
    print(
        f"{Fore.WHITE}Type any sentence for sentiment analysis, or type "
        f"{Fore.CYAN}'help'{Fore.WHITE} to view commands.\n"
    )

    valid_commands = {"summary", "reset", "history", "help"}

    while True:
        user_input = input(f"{Fore.WHITE}Agent {user_name} > ").strip()

        if not user_input:
            continue

        lower_input = user_input.lower()

        if lower_input == "exit":
            print(f"\n{Fore.CYAN}{Style.BRIGHT}=== FINAL MISSION REPORT FOR AGENT {user_name.upper()} ===")
            print(f"{Fore.GREEN}Total Positive Messages: {sentiment_counts['positive']}")
            print(f"{Fore.RED}Total Negative Messages: {sentiment_counts['negative']}")
            print(f"{Fore.YELLOW}Total Neutral Messages:  {sentiment_counts['neutral']}")
            total = sum(sentiment_counts.values())
            print(f"{Fore.CYAN}Total Messages Analyzed: {total}")
            print(f"{Fore.CYAN}{Style.BRIGHT}=== CONNECTION TERMINATED ===")
            break

        elif lower_input in valid_commands:
            execute_command(lower_input)

        else:
            analyze_sentiment(user_input)


if __name__ == "__main__":
    main()
