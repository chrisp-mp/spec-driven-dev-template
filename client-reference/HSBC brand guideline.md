# HSBC Brand Style Guide (2025)

A comprehensive guide for creating new digital projects aligned with HSBC's global brand identity.

***

## Logo Usage

- **Hexagon Icon:** Use the HSBC hexagon as the anchor for all brand communications. Three approved versions: Iconic, Open, and Cropped. Iconic Hexagon for primary contact; Open/Cropped Hexagons for content and messaging.[^1]
- **Never alter, rotate, or recolor the hexagon.**
- **Logo Colors:** The hexagon is always rendered in HSBC Red (\#DB0011) and white.

***

## Colours

### Primary Palette

| Name | HEX | RGB |
| :-- | :-- | :-- |
| HSBC Red | \#DB0011 | 219, 0, 17 |
| HSBC White | \#FFFFFF | 255, 255, 255 |
| HSBC Black | \#1D1D1B | 29, 29, 27 |
| HSBC Grey | \#B1B3B3 | 177, 179, 179 |

- Use **Red** for highlights and visual focus; pair with white or black backgrounds for maximum impact.
- Grey provides subtle backgrounds and supports AA accessibility contrast.

***

## Typography

- **Font:** Univers (customized for HSBC) or fallback Arial/Sans-Serif for digital.[^2][^3]
- **Creative Headlines:** Use bold weights for headlines and key messages. Body: regular weight, clear hierarchy.
- **No outlining or shadowing. Strict modern, clean, professional look.**

***

## Imagery \& Illustration

- **Photography:** Cinematic, expansive imagery. Diverse, inclusive, real people. No tokenism.[^4]
- **Illustrations:** Simple, isometric grid using 45° angles. Leverage Bauhaus principles (“less is more”, striking space, bold colors).
- **Hexagon Motif:** Use in frames, masks, and layouts for added brand impact.

***

## App Tiles \& Icon Design

- Always upload manual versions for light, dark, and tinted modes – don’t rely on algorithmic adjustments. Maintain core colors and hexagon clarity.
- Ensure color contrast in all modes for accessibility.

***

## Motion System

- 3 Principles: **Opening** (reveals, grows), **Advancing** (horizontal/diagonal movement), **Emulating** (natural, subject-driven motion).[^5]
- Use motion to invite users in (“opening up a world of opportunity”).

***

## Tone of Voice

- **Intelligent, warm, inclusive, and concise.**
- Avoid jargon. Focus on clarity for global, neurodiverse audiences. Write for people, not structures.[^6]
- Use gender-neutral language. Highlight stories over products.

***

## Diversity \& Inclusion

- Represent global identities, cultures, and body types.
- Use diverse names, avoid coded language.
- Alt text for all imagery. Null alt for decorative images (“alt=""”), meaningful and succinct descriptions for significant images.[^4]

***

## Accessibility

- Exceed legal requirements: digital experiences should be usable for disabled and neurodiverse audiences.[^7]
- Use high contrast, readable fonts, descriptive alt text.
- Ensure all components, buttons, and navigation meet WCAG AA or better.

***

## Design Principles

- **Angular:** Leverage hexagon angles in all design.[^8]
- **Tactically Red:** Use red for focus moments, not everywhere.
- **Clear:** Hierarchy and legibility come first.
- **Internationally Relatable:** Relevant and adaptable across markets.
- **Logical:** Every design element should serve a clear purpose.
- **Creatively Considered:** Encourage innovation within framework.

***

## HTML/CSS References

### Logo Example

```html
<img src="hsbc-logo.svg" alt="HSBC logo" style="width:120px; height:120px; background: #DB0011; border-radius: 0;" />
```


### Primary Color (CSS)

```css
:root {
  --hsbc-red: #DB0011;
  --hsbc-white: #FFFFFF;
  --hsbc-black: #1D1D1B;
  --hsbc-grey: #B1B3B3;
}
body {
  background: var(--hsbc-white);
  color: var(--hsbc-black);
}
.header {
  background: var(--hsbc-red);
  color: var(--hsbc-white);
  font-family: 'Univers', Arial, sans-serif;
}
```


### Button Example

```html
<button class="hsbc-btn">Primary Action</button>
```

```css
.hsbc-btn {
  background: var(--hsbc-red);
  color: var(--hsbc-white);
  font-family: 'Univers', Arial, sans-serif;
  border: none;
  border-radius: 3px;
  padding: 12px 24px;
  font-size: 1rem;
}
.hsbc-btn:focus {
  outline: 2px solid var(--hsbc-black);
  outline-offset: 2px;
}
```


***