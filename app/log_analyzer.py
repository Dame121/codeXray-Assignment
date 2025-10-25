import collections

def analyze_logs(log_file_path):
    """
    Parses a log file to count log levels and identify the top 5 errors.

    Args:
        log_file_path (str): The path to the log file.

    Returns:
        tuple: A tuple containing:
            - dict: A count of each log level (INFO, WARN, ERROR).
            - list: A list of tuples with the top 5 most frequent errors and their counts.
    """
    # Use dictionaries (hash maps) for efficient counting 
    log_level_counts = collections.defaultdict(int)
    error_counts = collections.defaultdict(int)

    try:
        with open(log_file_path, 'r') as f:
            for line in f:
                parts = line.strip().split()
                if len(parts) > 2:
                    # The log level is typically the 3rd part, e.g., "INFO:"
                    log_level = parts[2].replace(':', '')
                    log_level_counts[log_level] += 1

                    if log_level == 'ERROR':
                        # The rest of the line is the error message
                        error_message = ' '.join(parts[3:])
                        error_counts[error_message] += 1
    except FileNotFoundError:
        print(f"Error: Log file not found at {log_file_path}")
        return {}, []

    # Use sorting to find the top 5 most frequent errors [cite: 25, 26]
    top_5_errors = sorted(error_counts.items(), key=lambda item: item[1], reverse=True)[:5]

    return dict(log_level_counts), top_5_errors

if __name__ == '__main__':
    # Example of how to run this module directly for testing
    log_counts, top_errors = analyze_logs('sample.log')

    print("--- Log Level Counts ---")
    for level, count in log_counts.items():
        print(f"{level}: {count}")

    print("\n--- Top 5 Most Frequent Errors ---")
    for i, (error, count) in enumerate(top_errors):
        print(f"{i+1}. [Count: {count}] {error}")