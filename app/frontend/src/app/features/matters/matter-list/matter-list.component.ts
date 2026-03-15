import { CommonModule, DatePipe } from '@angular/common';
import { Component, OnInit, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { RouterLink } from '@angular/router';

import { MatterService } from '../../../core/services/matter.service';
import { PageHeaderComponent } from '../../../shared/components/page-header/page-header.component';
import { StatusBadgeComponent } from '../../../shared/components/status-badge/status-badge.component';
import { MatterListItem } from '../../../shared/types/api.models';

@Component({
  selector: 'app-matter-list',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterLink, DatePipe, PageHeaderComponent, StatusBadgeComponent],
  template: `
    <section class="page-frame">
      <app-page-header
        eyebrow="Matter Registry"
        title="Matter Registry"
        subtitle="Review seeded matters, inspect status, and jump into each dashboard from a calmer, dashboard-style workspace."
      />

      <section class="grid gap-6">
        <section class="panel">
          <div class="flex flex-col gap-4 lg:flex-row lg:items-center lg:justify-between">
            <div class="max-w-2xl">
              <p class="text-xs font-medium uppercase tracking-[0.28em] text-slate-500">Search and review</p>
              <h3 class="mt-2 text-lg font-medium text-slate-900">Quick access to active matters</h3>
              <p class="mt-2 text-sm text-slate-600">Search by case title, docket number, or party name to filter the registry instantly.</p>
            </div>

            <div class="w-full lg:max-w-md">
              <input
                [(ngModel)]="query"
                (ngModelChange)="loadMatters()"
                placeholder="Search by case title, docket number, or party name"
                class="w-full rounded-full border border-slate-200 bg-slate-50 px-5 py-3 text-sm text-slate-900 shadow-sm outline-none transition focus:border-slate-300 focus:bg-white focus:ring-4 focus:ring-slate-200/60"
              />
            </div>
          </div>
        </section>

        <section class="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
          <a
            class="group rounded-xl border border-slate-200 bg-white p-6 shadow-md transition hover:-translate-y-0.5 hover:border-slate-300 hover:shadow-lg"
            *ngFor="let matter of matters"
            [routerLink]="['/matters', matter.id]"
          >
            <div class="flex items-start justify-between gap-4">
              <div>
                <p class="text-xs font-medium uppercase tracking-[0.26em] text-slate-500">{{ matter.case_type || 'Matter' }}</p>
                <h3 class="mt-3 text-xl font-medium leading-8 text-slate-900">{{ matter.case_title }}</h3>
              </div>
              <app-status-badge [label]="matter.status" tone="success" />
            </div>
            <div class="mt-5 grid gap-3 text-sm text-slate-600">
              <p>{{ matter.docket_number || 'No docket number' }}</p>
              <p>{{ matter.court_agency || 'Agency TBD' }}{{ matter.branch ? ' · ' + matter.branch : '' }}</p>
            </div>
            <div class="mt-5 flex items-center justify-between gap-3">
              <span class="rounded-full bg-slate-100 px-3 py-1.5 text-xs font-semibold uppercase tracking-[0.18em] text-slate-700">
                {{ matter.current_stage }}
              </span>
              <span class="text-sm text-slate-500">Updated {{ matter.updated_at | date: 'mediumDate' }}</span>
            </div>
          </a>
        </section>

        <section class="panel" *ngIf="!matters.length">
          <p class="text-sm text-slate-600">No matters match the current search.</p>
        </section>
      </section>
    </section>
  `,
  styles: [``]
})
export class MatterListComponent implements OnInit {
  private readonly matterService = inject(MatterService);

  matters: MatterListItem[] = [];
  query = '';

  ngOnInit(): void {
    this.loadMatters();
  }

  loadMatters(): void {
    this.matterService.listMatters(this.query).subscribe((response) => {
      this.matters = response.items;
    });
  }
}
