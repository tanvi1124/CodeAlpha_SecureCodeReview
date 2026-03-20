import re
import sys

# List of vulnerability patterns
vulnerability_patterns = {
    "Hardcoded Password": r"(password\s*=\s*['\"].+['\"])",
    "Hardcoded API Key": r"(api[_-]?key\s*=\s*['\"].+['\"])",
    "Use of eval()": r"\beval\(",
    "Use of exec()": r"\bexec\(",
    "Command Injection Risk (os.system)": r"os\.system\(",
    "Command Injection Risk (subprocess)": r"subprocess\.(Popen|call|run)\(",
    "Weak Hashing (MD5)": r"hashlib\.md5\(",
    "Weak Hashing (SHA1)": r"hashlib\.sha1\(",
    "Debug Mode Enabled": r"debug\s*=\s*True",
    "SQL Query Concatenation": r"SELECT.*\+.*FROM"
}

# Function to scan the code
def scan_code(file_path):
    print("\n🔍 Starting Secure Code Review...\n")

    try:
        with open(file_path, "r") as file:
            lines = file.readlines()

        issues_found = 0

        for line_no, line in enumerate(lines, start=1):
            for vuln, pattern in vulnerability_patterns.items():
                if re.search(pattern, line, re.IGNORECASE):
                    issues_found += 1
                    print(f"[!] Vulnerability Detected")
                    print(f"    Type : {vuln}")
                    print(f"    Line : {line_no}")
                    print(f"    Code : {line.strip()}\n")

        if issues_found == 0:
            print("✅ No obvious vulnerabilities found.")

        else:
            print(f"⚠ Total Issues Found: {issues_found}")

    except FileNotFoundError:
        print("❌ File not found. Please check the file path.")

# Security recommendations
def show_recommendations():
    print("\n🔐 Secure Coding Recommendations\n")

    recommendations = [
        "Avoid hardcoding passwords or API keys. Use environment variables.",
        "Do not use eval() or exec() with untrusted input.",
        "Use parameterized SQL queries to prevent SQL Injection.",
        "Avoid os.system() for executing commands. Use safer subprocess methods.",
        "Use strong hashing algorithms like SHA256 or bcrypt.",
        "Disable debug mode in production environments.",
        "Validate and sanitize all user inputs.",
        "Use secure authentication and encryption methods."
    ]

    for i, rec in enumerate(recommendations, 1):
        print(f"{i}. {rec}")

# Main function
def main():
    print("======================================")
    print("   PYTHON SECURE CODE REVIEW TOOL")
    print("======================================")

    file_path = input("\nEnter the Python file path to audit: ")

    scan_code(file_path)

    show_recommendations()


if __name__ == "__main__":
    main()