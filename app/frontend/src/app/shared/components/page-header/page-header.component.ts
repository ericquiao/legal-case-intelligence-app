import { Component, Input } from '@angular/core';

@Component({
  selector: 'app-page-header',
  standalone: true,
  template: `
    <header class="grid gap-3">
      <p class="text-xs font-medium uppercase tracking-[0.28em] text-slate-500">{{ eyebrow }}</p>
      <h2 class="max-w-4xl text-3xl font-semibold tracking-tight text-slate-900 sm:text-4xl">{{ title }}</h2>
      <p class="max-w-3xl text-sm leading-7 text-slate-600 sm:text-base">{{ subtitle }}</p>
    </header>
  `
})
export class PageHeaderComponent {
  @Input() eyebrow = '';
  @Input() title = '';
  @Input() subtitle = '';
}
