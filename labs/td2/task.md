# Lab: Quantifying Technical Debt

## Learning Objectives
By the end of this lab, you will be able to:
1. Identify technical debt in existing code
2. Categorize different types of technical debt
3. Calculate the financial cost of technical debt
4. Propose solutions to address technical debt

## Background

Technical debt is the accumulation of defects, quality issues (such as difficult to read code), poor architecture, and poor design in existing solutions. Like financial debt, technical debt accrues "interest" in the form of increased maintenance costs, reduced productivity, and higher risk of defects.

## The Formula

To quantify technical debt, we use the following formula:

```
TD Cost = Σ(HRi × Hi × EOC) + HP + HI + SL + X/Bba

Where:
- T = Total number of employees involved in paying back the debt
- i = The individual employee
- HRi = Hourly rate of pay for that individual
- Hi = The hours that an individual worked in paying back the debt
- EOC = Employer's on cost (estimated at 40% of salary = 1.4)
- HP = Purchase cost of any hardware required
- HI = Installation cost of any hardware required
- SL = Cost of any software licenses
- X/Bba = An estimate of the damage to brand image
```

## Rate Card (in Euros/hour)

| Role | Rate (€/hour) |
|------|---------------|
| Project Manager | 32 |
| Architect | 33 |
| Lead Developer | 30 |
| Developer | 26 |
| Tester | 20 |
| Tech Support | 15 |
| Business Analyst | 32 |

## Your Task

You have been given a Python program (`order_processor.py`) that has accumulated significant technical debt. Your task is to:

### Part 1: Identify Technical Debt
Review the code and identify at least **5 different technical debt issues**. For each issue, document:
- The specific problem
- The type of technical debt (architecture, code quality, security, testing, etc.)
- The potential consequences if left unaddressed

### Part 2: Quantify the Cost

Choose **3 of the most critical issues** you identified and calculate the cost to fix them.

For each issue, estimate:
1. **Who needs to be involved** (roles and number of people)
2. **How long it will take** each person (in hours)
3. **Any additional costs** (tools, licenses, etc.)
4. **Calculate the total cost** using the formula above

### Part 3: Prioritize and Recommend 
1. Create a prioritized list of technical debt items based on:
   - Cost to fix
   - Risk if not fixed
   - Business impact

2. Write a brief recommendation (200-300 words) for management explaining:
   - The total technical debt cost
   - Why this debt should be addressed
   - A suggested timeline for addressing the debt

## Deliverables

Submit the following:
1. A document listing all identified technical debt issues
2. Detailed cost calculations for 3 critical issues
3. A prioritized list with recommendations

## Tips

- Consider both immediate costs and long-term "interest" (ongoing maintenance)
- Think about multiple aspects: security, maintainability, testability, scalability
- Be realistic with time estimates
- Remember that technical debt often requires testing time in addition to development time
- Consider the EOC (employer on-cost) multiplier of 1.4 in all calculations

## Example Calculation

If fixing a security vulnerability requires:
- 1 Developer for 4 hours
- 1 Tester for 2 hours
- 1 Lead Developer for 0.5 hours (code review)

The cost would be:
```
Cost = (26 × 4 × 1.4) + (20 × 2 × 1.4) + (30 × 0.5 × 1.4)
     = 145.60 + 56 + 21
     = €222.60
```
