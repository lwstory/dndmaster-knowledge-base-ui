# Review Checklist

## PRD Review

- [ ] All functional requirements are measurable and testable (SMART criteria)
- [ ] Each FR traces back to a user scenario or success criterion
- [ ] No implementation details leaked into requirements
- [ ] DM-secret visibility model addressed for every user-facing feature
- [ ] Character-scoped access enforced at every data touchpoint
- [ ] Billing model implications covered for new features
- [ ] Mobile responsiveness addressed
- [ ] Real-time streaming considered where applicable
- [ ] Pre-computed vs. live LLM call boundary is clear
- [ ] Entity hierarchy navigation works for all entity types
- [ ] Competitive differentiation preserved — don't commoditize unique features

## Architecture Review

- [ ] Campaign isolation maintained (no cross-campaign data leakage)
- [ ] No unnecessary LLM calls on page load
- [ ] Provenance chain intact for all displayed facts
- [ ] Visibility filtering applied server-side, not client-side
- [ ] Rate limiting and query scoping for inquiry endpoints
