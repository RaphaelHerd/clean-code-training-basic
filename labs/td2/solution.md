# ✅ Solution — Lab TD-02: Quantifying the Financial Cost of Technical Debt

---

## Task 1 — Technical Debt Issues Identified

| # | Problem | Type | Consequences if Ignored |
|---|---|---|---|
| 1 | **Hard-coded database credentials** — connection string with plain-text password in source code | Security / Configuration | Security breach, credentials in version control, cannot deploy to multiple environments, GDPR/PCI-DSS violations |
| 2 | **SQL injection vulnerability** — inventory queries built via string concatenation | Security / Code Quality | Database compromise, data breach, legal liability, potential data loss |
| 3 | **Monolithic class violating SRP** — `OrderProcessor` handles pricing, payment, email, database, and inventory in one method | Architecture / Design | Impossible to test in isolation, high coupling, every change risks breaking unrelated functionality |
| 4 | **Duplicated inventory update logic** — identical SQL query repeated three times across separate `if/elif/else` branches | Code Quality | Bug fixes must be applied in multiple places, violates DRY, high risk of divergence |
| 5 | **No error handling** — no try/except, no input validation, payments always succeed | Reliability | Application crashes on unexpected input, silent failures, data inconsistency, poor user experience |
| 6 | **Hard-coded business rules** — discount rates, shipping thresholds, and VAT rate are magic numbers embedded in the method | Maintainability / Configuration | Every business rule change requires a code change and redeployment, impossible to vary by region or A/B test |

---

## Task 2 — Cost Calculations

### Issue 1 — Fix SQL Injection Vulnerabilities

**Solution:** Implement parameterised queries; migrate to an ORM (e.g. SQLAlchemy).

| Role | Hours | Rate | EOC | Cost |
|---|---|---|---|---|
| Developer | 8 | €26 | 1.4 | €291.20 |
| Lead Developer | 2 | €30 | 1.4 | €84.00 |
| Tester | 4 | €20 | 1.4 | €112.00 |

```
Total: €487.20
```

> ⚠️ **Risk of inaction:** GDPR fines up to €20 million or 4% of annual revenue. The €487 investment is negligible against this exposure.

---

### Issue 2 — Refactor Monolithic Class (SRP)

**Solution:** Split `OrderProcessor` into `OrderService`, `PaymentService`, `EmailService`, `InventoryService`, and a repository layer.

| Role | Hours | Rate | EOC | Cost |
|---|---|---|---|---|
| Architect | 4 | €33 | 1.4 | €184.80 |
| Developer (×2) | 32 | €26 | 1.4 | €1,164.80 |
| Lead Developer | 4 | €30 | 1.4 | €168.00 |
| Tester (×2) | 16 | €20 | 1.4 | €448.00 |

```
Total: €1,965.60
```

> 💡 **Long-term savings:** Future feature development 30–40% faster, bug fixes 50% faster, testing 60% faster. Estimated savings over 12 months: €15,000–€20,000.

---

### Issue 3 — Implement a Test Suite

**Solution:** Write unit and integration tests targeting 80%+ code coverage; integrate with CI/CD pipeline.

| Role | Hours | Rate | EOC | Cost |
|---|---|---|---|---|
| Lead Developer | 2 | €30 | 1.4 | €84.00 |
| Developer (×2) | 24 | €26 | 1.4 | €873.60 |
| Tester | 12 | €20 | 1.4 | €336.00 |

```
Total: €1,293.60
```

> 💡 **ROI:** Average 283 defects per project × €148 cost per production defect = €41,884 potential exposure. Catching 50% of those defects early pays back the test investment in the first iteration.

---

## Task 3 — Prioritised Register and Management Recommendation

### Priority Matrix

| Priority | Issue | Cost to Fix | Risk if Ignored | Business Impact |
|---|---|---|---|---|
| **1** | SQL Injection | €487.20 | 🔴 Critical | Data breach, regulatory fines |
| **2** | Test Suite | €1,293.60 | 🔴 High | Frequent production bugs, no safety net |
| **3** | Architecture Refactoring | €1,965.60 | 🔴 High | Development slowing, high change risk |
| 4 | Hard-coded credentials | ~€350 | 🔴 Critical | Security breach |
| 5 | Error handling | ~€650 | 🟡 Medium | Application crashes, data inconsistency |
| 6 | Configuration management | ~€800 | 🟡 Medium | Inflexibility, redeployment for every rule change |

**Total for top 3 issues: €3,746.40**

---

### Management Recommendation

**Executive Summary**

Our order processing system has accumulated €3,746.40 in quantified technical debt across three critical areas: security vulnerabilities, absence of automated testing, and a monolithic architecture that violates fundamental design principles. Two of these issues — SQL injection and hard-coded credentials — represent an immediate legal and financial risk that dwarfs the cost of remediation.

**Why This Must Be Addressed Now**

The SQL injection vulnerability alone exposes the company to GDPR fines of up to €20 million or 4% of annual turnover. The €487 investment required to fix it is not an IT expense — it is risk mitigation. The remaining architectural issues compound over time: research cited in the presentation shows that unmanaged technical debt can grow 8× within six months, meaning today's €3,746 debt could exceed €30,000 by year end.

Beyond the financial risk, development velocity is declining. Without tests or clean architecture, every new feature introduces the risk of breaking existing functionality, slowing the team and reducing our ability to respond to market opportunities.

**Recommended Timeline**

- **Weeks 1–2:** Fix SQL injection and hard-coded credentials — critical security issues, do immediately
- **Weeks 3–6:** Implement the test suite — creates the safety net needed for safe refactoring
- **Weeks 7–12:** Refactor the monolithic architecture — enabled and protected by the test suite

**Total investment:** €3,746.40 over three months. Expected ROI: 400–500% within 12 months through productivity gains and prevented production incidents.

---

## Optional Extension — Compounding Interest and ROI

### Compounding Interest

If development velocity declines 15% per iteration due to unaddressed debt:

| Iteration | Velocity (items/sprint) | Estimated Cost of Lost Productivity |
|---|---|---|
| Now | 12 | — |
| Month 2 | 10.2 | ~€1,800 |
| Month 4 | 8.7 | ~€3,600 |
| Month 6 | 7.4 | ~€5,600 |

Projected total cost of inaction over 6 months: **~€11,000+**, growing faster than the debt itself.

### ROI — SQL Injection Fix

| | |
|---|---|
| One-time fix cost | €487.20 |
| Monthly developer time saved (no more security workarounds) | ~€300 |
| Risk-adjusted monthly saving (breach probability × average fine) | ~€2,100 |
| **Payback period** | **< 1 month** |
