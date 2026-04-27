# 🧪 Lab TD-02 — Quantifying the Financial Cost of Technical Debt

> 💻 **Coding Lab** &nbsp;|&nbsp; 🗂️ Topic: Technical Debt · Cost Quantification &nbsp;|&nbsp; 📐 Artifacts: Debt Register · Cost Calculations · Management Recommendation

---

## 📖 Context

Technical debt is not just a code quality problem — it is a financial one. Every piece of debt that accumulates in a codebase has a measurable cost: the hours required to fix it, the risk of not fixing it, and the ongoing "interest" paid in the form of slower development and higher defect rates.

In this lab you will analyse `order_processor.py`, a Python module with multiple serious technical debt issues, and apply the formula from the presentation to calculate the actual cost of fixing the most critical ones. The goal is to produce a concrete, financially grounded argument for addressing the debt — the kind of argument that resonates with management.

---

## 💰 Reference: Cost Formula

```
TD Cost = Σ(HRi × Hi × EOC) + HP + HI + SL + X/Bba

Where:
  HRi = Hourly rate of the individual employee
  Hi  = Hours that individual spent addressing the debt
  EOC = Employer on-cost multiplier (1.4 = 140% of salary)
  HP  = Hardware purchase cost (if any)
  HI  = Hardware installation cost (if any)
  SL  = Software licence cost (if any)
  X/Bba = Estimated brand damage
```

**Rate Card:**

| Role | Rate (€/hour) |
|---|---|
| Project Manager | 32 |
| Architect | 33 |
| Lead Developer | 30 |
| Developer | 26 |
| Tester | 20 |
| Tech Support | 15 |
| Business Analyst | 32 |

---

## ✅ Your Tasks

### 🔍 Task 1 — Identify Technical Debt

Open `order_processor.py` and read through the code carefully. Identify at least **5 distinct technical debt issues**. For each issue, document:

- The specific problem (what exactly is wrong?)
- The type of technical debt *(architecture, security, code quality, reliability, etc.)*
- The potential consequences if left unaddressed

Use this table as your register:

| # | Problem | Type | Consequences if Ignored |
|---|---|---|---|
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |

> 💡 **Tip:** Look beyond code style. Consider security, maintainability, testability, and scalability separately.

---

### 💶 Task 2 — Quantify the Cost

Select the **3 most critical issues** from your register and calculate the cost to fix each one using the formula above.

For each issue:
1. Define who needs to be involved and in what role
2. Estimate the hours required per person
3. Identify any additional costs (tools, licences, etc.)
4. Apply the formula

**Example calculation:**

```
Fixing a security vulnerability:
  1 Developer × 4 hours × 1.4 EOC  = €145.60
  1 Tester    × 2 hours × 1.4 EOC  = €56.00
  1 Lead Dev  × 0.5 hours × 1.4 EOC = €21.00

  Total: €222.60
```

---

### 📋 Task 3 — Prioritise and Recommend

**Prioritised debt register:**

Rank all identified debt items based on three factors:
- Cost to fix
- Risk if not fixed
- Business impact

| Priority | Issue | Cost to Fix | Risk if Ignored | Business Impact |
|---|---|---|---|---|
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |

**Management recommendation:**

Write a 200–300 word recommendation addressed to management covering:
- The total quantified cost of the top 3 debt items
- Why the debt must be addressed (risk, productivity, competitive impact)
- A suggested timeline for addressing it

---

## 📦 Deliverable

A completed debt register with at least 5 identified issues, detailed cost calculations for 3 critical items, a prioritised list, and a written management recommendation supported by the financial figures.

---

## 🔵 Optional Extension

Extend your analysis with two additional perspectives:

**Compounding interest:** Estimate how the cost of each unfixed item grows over time. If development velocity decreases by 15% per iteration due to accumulated debt, what is the projected cost after 6 months?

**ROI calculation:** For your top priority fix, calculate the return on investment. Compare the one-time fix cost against the ongoing monthly savings in developer time once the debt is resolved.

---

> 🚀 *Technical debt is the silent killer that stalks all projects. Give it a number — and it becomes a decision, not a surprise.*
