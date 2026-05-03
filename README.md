# 🚀 DevSecOps AWS Pipeline Project

## Live Application
http://3.93.62.146:8000

> Publicly accessible Python web application deployed on AWS EC2

---

## Overview
This project demonstrates deploying a Python-based web application to AWS EC2 and making it publicly accessible over the internet.

The goal is to showcase hands-on cloud engineering and DevSecOps fundamentals, including infrastructure setup, Linux server management, and network security configuration.

---

## Architecture

- Application hosted on AWS EC2 (Amazon Linux)
- Code managed with GitHub
- Remote access via SSH
- Security groups configured to allow HTTP traffic (port 8000)
- Public IP used to expose the application

---

## Technologies Used

- AWS EC2  
- Amazon Linux  
- Python  
- Git & GitHub  
- Linux CLI  
- Networking (ports, security groups)

---

## Deployment Steps

1. Created a Python web server application  
2. Pushed code to GitHub  
3. Launched EC2 instance in AWS  
4. Configured security group (opened port 8000)  
5. Connected via SSH  
6. Installed Python and Git  
7. Cloned repo to EC2  
8. Ran the application and validated public access  

---

## Security

- Configured AWS security groups to control inbound traffic  
- Only required ports exposed (SSH + app port)  
- Demonstrates basic cloud security principles  

---

## Key Learnings

- Deploying applications to AWS EC2  
- Managing Linux cloud servers  
- Configuring network access and troubleshooting issues  
- Understanding real-world public traffic hitting a server  

---

## Next Steps

- Add CI/CD pipeline (GitHub Actions or AWS CodePipeline)  
- Automate deployment  
- Add HTTPS with load balancer  
- Containerize with Docker  

---

## Author

Juan David Fuentes  
https://github.com/thejdfuentes
