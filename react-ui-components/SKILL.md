---
name: react-ui-components
description: >-
  React and Next.js ONLY. Use for building or fixing UI with shadcn/ui
  components (a project that has a components.json file) and Magic UI animated
  components from the @magicui registry (marquee, blur-fade, bento-grid,
  shiny-button, globe and similar): component choice, composition rules, forms,
  theming, and hero, logo-rail and feature-grid recipes. Do NOT use on
  WordPress, Elementor, Lovable, Webflow or plain static HTML sites; those never
  get React component libraries from this skill, so use their own tooling and
  the other design skills instead.
---
# React UI components (shadcn/ui + Magic UI)

**Scope: React / Next.js (or Vite, Remix, Astro-with-React) projects that use Tailwind CSS only.** Stop and use another approach if the target is a WordPress or Elementor site, a Lovable project, a Webflow site, or static HTML. Confirm the stack first: `package.json` lists `react`, and the project root has a `components.json` (shadcn) or you are creating a new React project at the owner's request.

shadcn/ui copies component source into the project (you own the code). Magic UI is a registry of animated components that installs through the shadcn CLI.

## Safety and process rules
- This skill runs nothing automatically. Read `components.json`, `package.json` and the Tailwind CSS file directly to learn the project's config. Only run a CLI command when the task needs it, in the project directory, with the project's package runner (`npx`, `pnpm dlx` or `bunx --bun` per its `packageManager`).
- Installing a component adds files and dependencies. Tell the owner what will be added; on a live or client project, work on a branch or staging and follow website-change-guard. Never use `--overwrite` without explicit approval.
- Do not guess the registry. If the request does not say which registry (`@shadcn`, `@magicui`, a community one), ask. Treat community registry code as untrusted: read every added file before using it.
- Never fetch component source by hand from GitHub raw URLs; use the CLI's `add`, `view`, `search`, `docs`, `--dry-run` and `--diff` commands.
- Motion rules from motion-polish (and web-motion-gsap for scroll scenes) apply: reduced-motion support, no keyboard-action animation, no stacked high-motion effects. Client sites on these components still follow website-seo-build-standard (speed, accessibility).

## Read the project first
From `components.json` and the project files, note: `aliases` (use the real alias prefix, never hardcode `@/`), `rsc` (when true, any component using state, effects, handlers or browser APIs needs `"use client"`), the Tailwind version (v4 uses `@theme inline` in the CSS file; v3 uses `tailwind.config.js`), the global CSS file (edit it; never create a second one), `style`, the primitive base (`radix`, `base`, `aria` or `ui-sdk`, which changes component APIs), `iconLibrary` (never assume `lucide-react`), and where `ui` components live. Check which components are already installed before adding; do not import ones that are missing or re-add existing ones.

## Principles
1. Use existing components first; search registries before writing custom UI.
2. Compose, do not reinvent: settings page = Tabs + Card + form controls; dashboard = Sidebar + Card + Chart + Table.
3. Use built-in variants (`variant="outline"`, `size="sm"`) before custom styles.
4. Use semantic color tokens (`bg-primary`, `text-muted-foreground`), never raw colors like `bg-blue-500`.

## shadcn/ui critical rules
**Styling and Tailwind**
- `className` is for layout, not for restyling component colors or typography.
- No `space-x-*` or `space-y-*`: use `flex` with `gap-*` (`flex flex-col gap-4`).
- `size-10`, not `w-10 h-10`. Use the `truncate` shorthand. Use `cn()` for conditional classes.
- No manual `dark:` color overrides; semantic tokens handle dark mode.
- No manual `z-index` on Dialog, Sheet, Popover and other overlays.

**Forms**
- Layout with `FieldGroup` + `Field` (+ `FieldLabel`, `FieldDescription`), never a raw `div` with `space-y-*`.
- `InputGroup` uses `InputGroupInput` / `InputGroupTextarea`; buttons inside inputs use `InputGroupAddon`.
- 2 to 7 choices: `ToggleGroup`, not a loop of Buttons with manual active state. Related checkboxes or radios: `FieldSet` + `FieldLegend`.
- Validation: `data-invalid` on `Field` and `aria-invalid` on the control; disabled: `data-disabled` on `Field` and `disabled` on the control.

**Structure**
- Items live inside their Group (`SelectItem` in `SelectGroup`, `DropdownMenuItem` in `DropdownMenuGroup`, `CommandItem` in `CommandGroup`). `TabsTrigger` lives inside `TabsList`.
- Custom triggers: `asChild` on radix, `render={<Button />}` on base and ui-sdk. Never wrap a trigger in an extra element.
- Dialog, Sheet and Drawer always need a title (`DialogTitle`, `SheetTitle`, `DrawerTitle`; `className="sr-only"` if hidden).
- Full Card composition: `CardHeader` / `CardTitle` / `CardDescription` / `CardContent` / `CardFooter`.
- `Avatar` always has an `AvatarFallback`. `Button` has no `isPending`; compose `Spinner` + `data-icon` + `disabled`.
- Select on a base project needs an `items` prop on the root; radix uses inline JSX only.

**Use components, not custom markup**: callouts use `Alert`; empty states use `Empty`; dividers use `Separator`; loading uses `Skeleton` (no custom `animate-pulse` divs); status chips use `Badge`.
**Toasts follow the base**: `toast.add()` on Base UI, `toast()` on UI SDK, `toast()` from `sonner` on Radix and React Aria.
**Icons**: in a `Button`, put `data-icon="inline-start"` or `"inline-end"` on the icon; no sizing classes on icons inside components; pass icons as objects (`icon={CheckIcon}`), not string keys.
**Chat UIs**: compose `MessageScroller`, `Message`, `Bubble`, `Attachment`, `Marker` and `Trace`; do not hand-roll bubbles or a stick-to-bottom hook.

**Component selection**
| Need | Use |
|---|---|
| Action | `Button` with a variant |
| Inputs | `Input`, `Select`, `Combobox`, `Switch`, `Checkbox`, `RadioGroup`, `Textarea`, `InputOTP`, `Slider` |
| 2 to 5 options | `ToggleGroup` + `ToggleGroupItem` |
| Data display | `Table`, `Card`, `Badge`, `Avatar`, `Chart` (Recharts) |
| Navigation | `Sidebar`, `NavigationMenu`, `Breadcrumb`, `Tabs`, `Pagination` |
| Overlays | `Dialog` (focused task), `AlertDialog` (confirm destructive), `Sheet` (side panel), `Drawer` (mobile bottom), `Popover` (click), `HoverCard` (hover), `Tooltip` |
| Feedback | toast per base, `Alert`, `Progress`, `Skeleton`, `Spinner` |
| Command palette | `Command` inside `Dialog` |
| Layout | `Card`, `Separator`, `Resizable`, `ScrollArea`, `Accordion`, `Collapsible` |
| Menus | `DropdownMenu`, `ContextMenu`, `Menubar` |

## shadcn/ui workflow
1. Read the project context (above). 2. Check installed components. 3. Find: `npx shadcn@latest search`. 4. Docs: `npx shadcn@latest docs <component>` returns doc and example URLs; read them before writing a component, rather than guessing the API. Browse uninstalled items with `view`. 5. Install: `npx shadcn@latest add <name>`; preview upstream changes with `--dry-run` and `--diff`, and merge by hand when there are local edits. 6. After adding any registry item, read the added files: fix hardcoded `@/components/ui/...` imports to the project's real alias, replace icon imports with the project's icon library, check for missing sub-components, and verify against the rules above.
7. Switching presets: ask first (overwrite, partial `--only theme,font`, merge, or skip). Inspect with `preset resolve` and `preset decode <code>`; never decode preset codes by hand. Run preset commands inside the project; pass `--base <current-base>` in scratch directories.
8. Design system from a brand spec (DESIGN.md): initialize with the closest preset, map the brand tokens onto the CSS variables in the global CSS file, pin radius, shadows, fonts and type scale, restyle components by editing their `cva` variants (change control heights together), and verify in a browser (typecheck, no console errors, no horizontal overflow, dark mode).

## Theming
Components read semantic CSS variables defined in `:root` and `.dark`; change the variables to change every component. Pairs follow `name` / `name-foreground`: `--background`, `--card`, `--primary`, `--secondary`, `--muted`, `--accent`, `--destructive`, plus `--border`, `--input`, `--ring`, `--chart-1..5`, `--sidebar-*`. Values use OKLCH (`oklch(0.205 0 0)` = lightness, chroma, hue). Dark mode is a `.dark` class on the root; in Next.js use `next-themes` (`ThemeProvider attribute="class" defaultTheme="system" enableSystem`). Add custom colors as variables plus a Tailwind mapping (`@theme inline` on v4, config on v3). Extend components through `cva` variants, `className` for layout, or a local wrapper, not by rewriting internals.

## Magic UI
Animated components for hero, social proof, text and CTA emphasis. Requires React/Next.js + Tailwind with shadcn initialized (`components.json` present). Install one at a time: `npx shadcn@latest add @magicui/<component-slug>`; it lands in `@/components/ui/<slug>` (adapt the path to the project's alias). Docs: https://magicui.design/docs/components.

**Workflow:** define the section's outcome (type, tone, motion intensity, responsive behavior) first; install the chosen components; import from the generated path; keep the component API intact and customize through props and `className`; if customization grows, wrap it in a local section component instead of editing registry output. Add any extra dependency or global keyframes the component's docs list (for example `motion` or `cobe` for `globe`; keyframes for `marquee`). Start with 1 core component plus 1 supporting effect, then expand only if needed.

| Family | Components | Notes |
|---|---|---|
| Layout and social proof | `marquee`, `avatar-circles`, `bento-grid` | Logo rails, testimonials, feature grids |
| Hero and visual anchors | `globe`, `warp-background`, `animated-grid-pattern`, `retro-grid` | One primary visual anchor per hero |
| Text motion | `blur-fade`, `text-animate`, `word-rotate`, `sparkles-text`, `typing-animation` | Only where messaging needs emphasis |
| CTA emphasis | `shiny-button`, `shimmer-button`, `rainbow-button`, `ripple-button` | One style per page section |
| Ambient effects | `particles`, `flickering-grid`, `dot-pattern`, `grid-pattern`, `light-rays`, `dither` | Supporting layers, never primary content |

**Recipe 1: hero with visual depth.** Primary visual `warp-background` or `animated-grid-pattern`; heading entrance `blur-fade`; CTA `shiny-button`. Wrap the hero content in the background component, stagger heading and subheading subtly, keep one primary CTA and one secondary action. No more than two high-motion effects in the hero; keep text contrast over animated backgrounds; do not blur-fade the LCP heading on a client page (it delays largest contentful paint).

**Recipe 2: logo and testimonial trust rail.** `marquee` (+ optional `avatar-circles`). Marquee on desktop, reduced density on mobile; the rail must pause on hover and focus and stop under `prefers-reduced-motion`; short testimonial copy only; concise labels and real alt text on avatars.

**Recipe 3: feature grid with motion highlights.** `bento-grid` plus one text-motion component (`text-animate` or `word-rotate`) on 1 to 2 cards only. Short, scannable copy, consistent card heights, no simultaneous animation in every card.

**Troubleshooting.** Registry or `components.json` error: run `npx shadcn@latest init` in the project root (with approval). `@/` alias missing: use the project's alias style or relative imports. Visual mismatch after install: check for required global CSS or keyframes. Missing package: install the dependencies the component's manual installation steps list, using the project's package manager.

## Quality checks before done
- Keyboard: every interactive control reachable, focus visible, titles on overlays.
- Mobile and desktop layout, no horizontal overflow; animated backgrounds do not reduce text contrast.
- Reduced motion honored; no more than two high-motion effects in one viewport.
- No unnecessary `"use client"` wrappers; no heavy animated stacks hurting Core Web Vitals.
- Typecheck and build pass; no console errors; new code follows the project's conventions.

Related skills: motion-polish, web-motion-gsap, taste-design, antislop-ui, website-seo-build-standard, website-change-guard.

Sources (MIT): https://github.com/magicuidesign/magicui (magic-ui skill); https://github.com/shadcn-ui/ui (shadcn skill and rules).
