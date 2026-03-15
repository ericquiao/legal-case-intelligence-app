import { Component, Input } from '@angular/core';

@Component({
  selector: 'app-status-badge',
  standalone: true,
  template: `
    <span
      class="inline-flex items-center rounded-full border px-3 py-1 text-xs font-semibold tracking-wide"
      [class.border-emerald-200]="tone === 'success'"
      [class.bg-emerald-50]="tone === 'success'"
      [class.text-emerald-700]="tone === 'success'"
      [class.border-amber-200]="tone === 'warn'"
      [class.bg-amber-50]="tone === 'warn'"
      [class.text-amber-700]="tone === 'warn'"
      [class.border-slate-200]="tone === 'default'"
      [class.bg-slate-100]="tone === 'default'"
      [class.text-slate-700]="tone === 'default'"
    >
      {{ label }}
    </span>
  `,
  styles: [``]
})
export class StatusBadgeComponent {
  @Input() label = '';
  @Input() tone: 'default' | 'success' | 'warn' = 'default';
}
