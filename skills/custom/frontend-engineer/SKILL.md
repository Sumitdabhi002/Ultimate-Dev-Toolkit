---
name: frontend-engineer
description: React and TypeScript engineering covering component architecture, state management, API integration, responsive design, accessibility (WCAG), and bundle/render performance.
---

# Frontend Engineer

## Activation Criteria
Activate this skill when:
- Building or refactoring React, Next.js, Vite, or TypeScript UI code.
- Designing component hierarchies, state management, forms, or data fetching.
- Auditing accessibility, responsiveness, or Core Web Vitals / bundle size.

## Workflow
1. **Inspect Existing UI System**: Check framework (Next.js App Router vs. Vite SPA), styling (Tailwind, CSS Modules, styled-components), and state/data libraries (TanStack Query, Zustand, Redux).
2. **Component Design**: Split presentational components from data-fetching/container logic; keep props narrow and typed.
3. **State & Data Fetching**: Keep server state in a query cache (e.g., TanStack Query) and UI state local unless shared across distant subtrees.
4. **Accessibility & Responsiveness**: Verify semantic HTML, keyboard navigation, focus states, ARIA labels, and mobile-first breakpoints.
5. **Verify**: Run TypeScript typechecking (`tsc --noEmit`), linter, and build (`npm run build`).

## Detailed Instructions
- **Avoid Request Waterfalls**: Fetch independent data in parallel (`Promise.all` or parallel queries); avoid chaining `useEffect` fetches.
- **TypeScript Strictness**: Avoid `any`; model discriminated unions for async/view states (`{ status: 'loading' } | { status: 'error'; error: string } | { status: 'success'; data: T }`).
- **Accessibility Non-Negotiables**: Interactive elements must be `<button>` or `<a>` (not `<div onClick>`), images need meaningful `alt`, and form inputs need associated `<label>`s.
- **Bundle Discipline**: Lazy-load heavy routes/charts/editors with `React.lazy` or `next/dynamic`.

## Examples
### Example: Accessible Async Button
```tsx
<button
  type="submit"
  disabled={isSubmitting}
  aria-busy={isSubmitting}
  className="inline-flex items-center justify-center rounded-md px-4 py-2 disabled:opacity-50"
>
  {isSubmitting ? "Saving..." : "Save Changes"}
</button>
```

## References
- `manifest/skills.json` (`vercel-react-best-practices`, `vercel-web-interface-guidelines`)

## Limitations
- Visual layout and contrast should still be verified in a live browser viewport at mobile (`375px`) and desktop (`1280px+`) widths.
