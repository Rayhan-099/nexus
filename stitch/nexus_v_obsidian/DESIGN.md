# Design System Specification: The Kinetic Trust Framework

## 1. Overview & Creative North Star
**Creative North Star: "The Sentinel of Precision"**

This design system moves beyond the cold, static nature of traditional fintech to embrace a "Cyber-Physical" aesthetic. It is inspired by the tactical clarity of high-performance automotive interfaces and the sophisticated security of private banking. We achieve a premium feel not through decoration, but through **intentional restraint and atmospheric depth**.

To break the "template" look, we utilize **Asymmetric Weighting**. This means grouping dense, technical data (Secondary Cyan) against expansive, breathable voids of Deep Midnight. We avoid rigid, centered layouts in favor of intentional focal points—where the eye is led by glowing status indicators rather than structural lines.

---

### 2. Colors & Surface Philosophy
The palette is built on the concept of "Deep Space Hierarchy," where the interface feels like a physical cockpit floating in a dark environment.

#### The "No-Line" Rule
**Explicit Instruction:** You are prohibited from using 1px solid borders for sectioning. Structural boundaries must be defined solely through background color shifts or tonal transitions.
*   **Correct:** A `surface-container-low` card sitting on a `surface` background.
*   **Incorrect:** A card with a `#72757D` 1px border.

#### Surface Hierarchy & Nesting
Treat the UI as layered sheets of obsidian and frosted glass.
- **Base Layer:** `surface` (#0A0E14) - The infinite canvas.
- **Secondary Level:** `surface-container-low` (#0F141A) - For secondary navigation or sidebar backgrounds.
- **Active Level:** `surface-container-high` (#1B2028) - For interactive cards and primary modules.
- **Floating Level:** `surface-bright` (#262C36) - For modals and tooltips.

#### The "Glass & Gradient" Rule
For "high-trust" moments (investment summaries, biometric prompts), use **Glassmorphism**.
- **Token:** `surface-variant` at 15% opacity.
- **Effect:** `backdrop-filter: blur(24px)`.
- **Signature Texture:** Primary CTAs should use a linear gradient from `primary` (#8EFF71) to `primary-container` (#2FF801) at a 135° angle to create a "liquid light" effect.

---

### 3. Typography: The Editorial Edge
We pair the technical precision of **Inter** with the architectural character of **Space Grotesk** to convey authority.

*   **Display & Headlines (Space Grotesk):** These are your "Statement" tiers. Use `display-lg` and `headline-md` to anchor the page. The exaggerated geometry of Space Grotesk feels engineered and custom.
*   **Body & Titles (Inter):** These are for high-readability data. 
    *   **The Data Rule:** When displaying financial figures or connectivity speeds, use `title-lg` with a `font-weight: 700`.
*   **Labeling:** `label-sm` is used for metadata, always in `on-surface-variant` to maintain the hierarchy of information.

---

### 4. Elevation & Depth
Depth is achieved via **Tonal Layering** rather than traditional drop shadows.

*   **The Layering Principle:** To lift a component, move one step up the surface-container scale. A `surface-container-highest` panel on a `surface-container` background creates an immediate, sophisticated lift.
*   **Ambient Shadows:** For floating elements (modals), use a shadow color of `primary` at 8% opacity with a `48px` blur. This creates a "glow" rather than a "shadow," mimicking the light emitted from a cyber-physical screen.
*   **The "Ghost Border" Fallback:** If accessibility requires a border, use `outline-variant` at **10% opacity**. It should be felt, not seen.
*   **Corner Radius:** A mandatory `md` (1.5rem/24px) radius applies to all primary containers to mimic the ergonomic curves of high-end hardware.

---

### 5. Components

#### Buttons
*   **Primary:** High-Intensity `primary` (#8EFF71) background. No border. Text in `on-primary`. On hover, add a `primary` outer glow (8px blur).
*   **Secondary:** `surface-variant` at 15% opacity with `backdrop-blur`. Text in `secondary` (Cyan).
*   **Tertiary:** Transparent background. Text in `on-surface`. Underline only on hover.

#### Input Fields
*   **Style:** Forgo the "box." Use a `surface-container-lowest` background with a 24px corner radius.
*   **Active State:** The bottom edge glows with a 2px `primary` (Neon Green) highlight. Avoid full-border glows.

#### Cards & Lists
*   **No Dividers:** Vertical white space from our spacing scale is the only allowed separator.
*   **Interactive Cards:** Must use `surface-container-high`. Upon hover, the background should shift to `surface-container-highest` with a subtle transition (200ms ease-out).

#### Status Indicators (The "Pulse")
*   **Live Action:** Use a 4px circular dot of `primary` with a concentric pulse animation to indicate real-time connectivity.

---

### 6. Do's and Don'ts

#### Do
*   **DO** use asymmetry. Place a large `display-lg` header on the left with a small `label-md` status on the far right to create a "wide-screen" cinematic feel.
*   **DO** use `secondary` (Cyan) exclusively for data visualization, graphs, and tech-stats.
*   **DO** leave at least 48px of padding (Spcing XL) between major layout blocks to maintain the "premium" breathability.

#### Don't
*   **DON'T** use pure white (#FFFFFF). Use `on-surface` (#F1F3FC) to prevent retinal strain in dark mode.
*   **DON'T** use standard 4px or 8px corners. If it's not `24px` (md) or `full`, it doesn't belong in this system.
*   **DON'T** use 100% opaque borders. They flatten the UI and destroy the "glass" illusion.