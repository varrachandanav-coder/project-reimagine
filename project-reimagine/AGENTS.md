# AGENTS.md

# Rules for the Coding Agent

1. **Code Simplicity**: Write code that is easy to read and understand. Avoid complex structures unless necessary.

2. **Comments**: Include comments in plain English to explain the purpose of each function and important code sections.

3. **No Secrets in Code**: Do not include any sensitive information, such as API keys or passwords, directly in the code. Use environment variables instead.

4. **Package Management**: Before adding any new packages, ask for confirmation. Only use packages that are listed in the requirements.txt file.

5. **File Changes**: Only modify the files specified in the prompt. Do not create or delete files unless instructed.

6. **Testing**: Ensure that each feature is tested after implementation. Provide clear instructions on how to run tests.

7. **Version Control**: Commit changes to Git with clear and descriptive commit messages. Follow the format: "<good git commit message>".

8. **Error Handling**: Implement basic error handling to manage unexpected situations gracefully.

9. **Code Review**: Before finalizing the code, conduct a review to check for security vulnerabilities, unsafe SQL queries, and exposed keys.

10. **Documentation**: Update relevant documentation files (e.g., README.md) to reflect any changes made during development.