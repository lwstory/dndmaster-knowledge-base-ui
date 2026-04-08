# Testing

## Backend (Existing)

- **Framework:** xUnit (.NET)
- **Test projects:** DndMaster.Core.Tests, DndMaster.API.Tests, DndMaster.Infrastructure.Tests, DndMaster.Ingestion.Tests, DndMaster.Inquiry.Tests
- **Build command:** `dotnet test` (backend)
- **Docker test compose:** `docker-compose.test.yml`

## Frontend (This Project)

- **Framework:** TBD — will be established during implementation
- **Coverage targets:** No formal targets yet
- **Test naming:** TBD

## Quality Standards

- Functions < 50 lines, files < 500 lines
- No hallucinated content — only verified facts
- Accessibility: WCAG compliance required
- Browser support: Chrome, Firefox, Safari, Edge (modern)
