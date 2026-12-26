# Scoring Methodology

RepoDoctor evaluates repositories using weighted
filesystem-based health checks.

## Calculation

Health Score = (Earned Weight / Total Weight) * 100

A passed check earns its full assigned weight.
A failed check earns zero points.

## Weights

| Check | Weight |
|---|---:|
| README | 20 |
| License | 20 |
| Automated tests | 20 |
| CI/CD | 15 |
| Documentation | 10 |
| Contributing guidelines | 10 |
| Gitignore | 5 |

## Grades

| Score | Grade |
|---|---|
| 90-100 | Excellent |
| 75-89 | Good |
| 50-74 | Fair |
| 0-49 | Needs Improvement |

## Design decisions

README, licensing and automated tests receive
higher weights because they support usability,
reuse and maintainability.

## Limitations

The score measures detectable repository essentials.

A high score does not guarantee:

- Secure software
- Correct implementation
- High-quality documentation
- Passing automated tests
- Successful CI/CD execution
- Valid licensing

The scoring weights are specific to RepoDoctor
and may evolve in future releases.