**Belgian Cat's results scraper**

## Goal
Set up a CI/CD environement for the project.

## 📚 Learning Objectives of the project:
- Understand GitHub Actions workflows.  
- Run automated build & test jobs (CI).  
- Simulate deployments to multiple environments (CD).  
- Use GitHub Environments & approvals.  
- Work with branches and branch protections. 

ci-cd-project/
├─ app/
│   └─ main.py              # entrypoint (menu + dashboard)
    └─ scraper.py           # scraping functions
    └─ data/
        └─ players.csv      # players info
        └─ matches.csv      # match schedule + results
├─ requirements.txt
└─ tests/
    └─ test_app.py
