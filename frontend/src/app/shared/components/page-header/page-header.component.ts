import { Component, Input } from '@angular/core';

@Component({
  selector: 'app-page-header',
  standalone: true,
  template: `
    <header class="header-wrap">
      <p class="eyebrow">{{ eyebrow }}</p>
      <h2>{{ title }}</h2>
      <p class="subtitle">{{ subtitle }}</p>
    </header>
  `,
  styles: [`
    .header-wrap {
      display: grid;
      gap: 0.45rem;
    }

    .eyebrow {
      margin: 0;
      text-transform: uppercase;
      letter-spacing: 0.16em;
      font-size: 0.72rem;
      color: var(--accent-deep);
    }

    h2 {
      margin: 0;
      font-family: var(--font-display);
      font-size: clamp(2rem, 5vw, 3.5rem);
      line-height: 0.94;
      max-width: 12ch;
    }

    .subtitle {
      margin: 0;
      max-width: 58ch;
      color: var(--ink-soft);
      line-height: 1.7;
    }
  `]
})
export class PageHeaderComponent {
  @Input() eyebrow = '';
  @Input() title = '';
  @Input() subtitle = '';
}
