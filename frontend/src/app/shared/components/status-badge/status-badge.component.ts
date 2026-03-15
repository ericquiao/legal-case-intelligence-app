import { Component, Input } from '@angular/core';

@Component({
  selector: 'app-status-badge',
  standalone: true,
  template: `<span class="badge" [class.badge-success]="tone === 'success'" [class.badge-warn]="tone === 'warn'">{{ label }}</span>`,
  styles: [`
    .badge {
      display: inline-flex;
      align-items: center;
      padding: 0.35rem 0.7rem;
      border-radius: 999px;
      background: rgba(16, 33, 48, 0.08);
      color: var(--ink);
      font-size: 0.8rem;
      font-weight: 600;
    }

    .badge-success {
      background: rgba(47, 111, 82, 0.14);
      color: var(--success);
    }

    .badge-warn {
      background: rgba(138, 97, 51, 0.14);
      color: var(--warning);
    }
  `]
})
export class StatusBadgeComponent {
  @Input() label = '';
  @Input() tone: 'default' | 'success' | 'warn' = 'default';
}
