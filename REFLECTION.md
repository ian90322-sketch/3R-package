# Reflection

## Ian Shih

### 1. What I Learned

Before taking this course, I mainly focused on statistical analysis and writing programs to solve data-related problems. However, a program that works on my own computer is not necessarily easy for others to use or reproduce.

Through this course, I learned how to transform analytical code into a complete software application using Python packages, Git, GitHub Actions, automated testing, FastAPI, Streamlit and Docker.

For the final project, I developed a semiconductor yield monitoring dashboard using the UCI SECOM dataset. The project helped me understand how statistical analysis can be delivered through a user-friendly interface.

### 2. Problems I Solved

During development, I encountered several practical challenges:

- Python package naming and installation errors.
- Docker permission issues.
- Dependency management across different Python environments.
- Docker Hub authentication and access token permissions.
- Communication between frontend and backend containers.
- Validation and error handling for invalid CSV inputs.

By debugging these problems, I gained a better understanding of software environments, testing and system integration.

### 3. The Three Rs

This course helped me understand the importance of making analytical work reliable, reproducible and reusable.

Automated tests and continuous integration improve confidence in the correctness of the software.

Docker and fixed dependency versions make the execution environment easier to reproduce.

Separating statistical functions from the command-line interface, API and frontend makes the analytical code reusable in different applications.

In this project, I verified reproducibility by comparing the outputs of the local Python environment and the Docker container. Both produced identical analysis results.

### 4. Future Applications

I would like to apply these techniques to semiconductor manufacturing and industrial data analysis.

Instead of providing only statistical reports or individual scripts, I hope to develop reusable analytical applications that help engineers monitor manufacturing quality, identify potential process abnormalities and make more informed decisions.

### 5. Action Plan

My next three steps are:

1. Identify a real manufacturing or data analysis workflow that involves repetitive reporting.
2. Convert the analytical workflow into a reusable Python package with automated tests.
3. Develop a dashboard and deploy the complete application using Docker.

Target start date: January 2027.

### 6. Conclusion

The most valuable lesson from this course is that developing an analytical model is only one part of solving a real-world problem.

A useful analytical application should also be maintainable, testable, reproducible and accessible to its intended users.

This final project allowed me to connect my statistical knowledge with practical software engineering skills.