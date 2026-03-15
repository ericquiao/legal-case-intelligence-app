import { CommonModule, DatePipe } from '@angular/common';
import { Component, OnInit, inject } from '@angular/core';
import { ActivatedRoute, RouterLink } from '@angular/router';

import { MatterService } from '../../../core/services/matter.service';
import { PageHeaderComponent } from '../../../shared/components/page-header/page-header.component';
import { StatusBadgeComponent } from '../../../shared/components/status-badge/status-badge.component';
import { MatterDashboardResponse } from '../../../shared/types/api.models';

@Component({
  selector: 'app-matter-dashboard',
  standalone: true,
  imports: [CommonModule, DatePipe, RouterLink, PageHeaderComponent, StatusBadgeComponent],
  template: `
    <section class="page-frame" *ngIf="dashboard; else loadingState">
      <app-page-header
        eyebrow="Matter Dashboard"
        [title]="dashboard.matter.case_title"
        subtitle="A compact litigation dashboard showing the matter core, linked uploads, and confirmed hearings from the mock workflow."
      />

      <section class="grid gap-6 xl:grid-cols-[minmax(0,1.6fr)_360px]">
        <div class="grid gap-6">
          <section class="panel">
            <div class="flex flex-col gap-5 lg:flex-row lg:items-start lg:justify-between">
              <div>
                <p class="text-sm text-slate-500">{{ dashboard.matter.docket_number || 'No docket number' }}</p>
                <div class="mt-4 flex flex-wrap gap-2">
                  <app-status-badge [label]="dashboard.matter.status" tone="success" />
                  <app-status-badge [label]="dashboard.matter.current_stage" tone="warn" />
                </div>
              </div>

              <a class="button-secondary inline-flex items-center no-underline" routerLink="/uploads">Upload another document</a>
            </div>

            <div class="mt-6 grid gap-4 md:grid-cols-3">
              <article class="metric-card">
                <span>Total documents</span>
                <strong>{{ dashboard.activity_summary.total_documents }}</strong>
              </article>
              <article class="metric-card">
                <span>Total hearings</span>
                <strong>{{ dashboard.activity_summary.total_hearings }}</strong>
              </article>
              <article class="metric-card">
                <span>Court / agency</span>
                <strong>{{ dashboard.matter.court_agency || 'TBD' }}</strong>
              </article>
            </div>
          </section>

          <section class="grid gap-6 lg:grid-cols-2">
            <section class="panel">
              <div class="flex items-center justify-between gap-3">
                <div>
                  <p class="text-xs font-medium uppercase tracking-[0.28em] text-slate-500">Recent uploads</p>
                  <h3 class="mt-2 text-lg font-medium text-slate-900">Matter documents</h3>
                </div>
                <span class="rounded-full bg-slate-50 px-3 py-1 text-xs font-medium text-slate-600 ring-1 ring-slate-200">
                  {{ dashboard.recent_documents.length }} file{{ dashboard.recent_documents.length === 1 ? '' : 's' }}
                </span>
              </div>

              <div class="mt-5 grid gap-3" *ngIf="dashboard.recent_documents.length; else noDocs">
                <article *ngFor="let document of dashboard.recent_documents" class="rounded-xl border border-slate-200 bg-slate-50 p-4">
                  <strong class="block text-sm font-medium text-slate-900">{{ document.filename }}</strong>
                  <p class="mt-2 text-sm text-slate-600">{{ document.document_type || 'Legal Document' }}</p>
                  <span class="mt-3 block text-sm text-slate-500">{{ document.uploaded_at | date: 'medium' }}</span>
                </article>
              </div>

              <ng-template #noDocs>
                <p class="text-sm text-slate-600">No linked documents yet.</p>
              </ng-template>
            </section>

            <section class="panel">
              <div class="flex items-center justify-between gap-3">
                <div>
                  <p class="text-xs font-medium uppercase tracking-[0.28em] text-slate-500">Hearings</p>
                  <h3 class="mt-2 text-lg font-medium text-slate-900">Upcoming schedule</h3>
                </div>
                <span class="rounded-full bg-slate-50 px-3 py-1 text-xs font-medium text-slate-600 ring-1 ring-slate-200">
                  {{ dashboard.hearings.length }} item{{ dashboard.hearings.length === 1 ? '' : 's' }}
                </span>
              </div>

              <div class="mt-5 grid gap-3" *ngIf="dashboard.hearings.length; else noHearings">
                <article *ngFor="let hearing of dashboard.hearings" class="rounded-xl border border-slate-200 bg-slate-50 p-4">
                  <div class="flex items-start justify-between gap-3">
                    <strong class="block text-sm font-medium text-slate-900">{{ hearing.purpose || 'Hearing' }}</strong>
                    <app-status-badge [label]="hearing.confirmation_status" tone="default" />
                  </div>
                  <p class="mt-2 text-sm text-slate-600">{{ hearing.hearing_date | date: 'fullDate' }}</p>
                  <span class="mt-3 block text-sm text-slate-500">
                    {{ hearing.hearing_time ? hearing.hearing_time.slice(0, 5) : 'Time pending' }} · {{ hearing.status }}
                  </span>
                </article>
              </div>

              <ng-template #noHearings>
                <p class="text-sm text-slate-600">No hearings linked yet.</p>
              </ng-template>
            </section>
          </section>
        </div>

        <aside class="grid gap-6">
          <section class="panel">
            <p class="text-xs font-medium uppercase tracking-[0.28em] text-slate-500">Matter summary</p>
            <dl class="mt-5 grid gap-4">
              <div class="rounded-xl bg-slate-50 p-4">
                <dt class="text-xs uppercase tracking-[0.22em] text-slate-500">Client</dt>
                <dd class="mt-2 text-sm font-medium text-slate-900">{{ dashboard.matter.client_name || 'Not specified' }}</dd>
              </div>
              <div class="rounded-xl bg-slate-50 p-4">
                <dt class="text-xs uppercase tracking-[0.22em] text-slate-500">Opposing party</dt>
                <dd class="mt-2 text-sm font-medium text-slate-900">{{ dashboard.matter.opposing_party || 'Not specified' }}</dd>
              </div>
              <div class="rounded-xl bg-slate-50 p-4">
                <dt class="text-xs uppercase tracking-[0.22em] text-slate-500">Branch</dt>
                <dd class="mt-2 text-sm font-medium text-slate-900">{{ dashboard.matter.branch || 'Not assigned' }}</dd>
              </div>
              <div class="rounded-xl bg-slate-50 p-4">
                <dt class="text-xs uppercase tracking-[0.22em] text-slate-500">Last updated</dt>
                <dd class="mt-2 text-sm font-medium text-slate-900">{{ dashboard.activity_summary.last_updated | date: 'medium' }}</dd>
              </div>
            </dl>
          </section>

          <section class="panel">
            <p class="text-xs font-medium uppercase tracking-[0.28em] text-slate-500">Notes</p>
            <p class="mt-4 rounded-xl bg-slate-50 p-4 text-sm leading-7 text-slate-600">
              {{ dashboard.matter.notes || 'No additional matter notes available.' }}
            </p>
          </section>
        </aside>
      </section>
    </section>

    <ng-template #loadingState>
      <section class="page-frame">
        <app-page-header eyebrow="Matter Dashboard" title="Loading matter dashboard..." subtitle="Fetching the latest matter summary from the local API." />
      </section>
    </ng-template>
  `,
  styles: [``]
})
export class MatterDashboardComponent implements OnInit {
  private readonly route = inject(ActivatedRoute);
  private readonly matterService = inject(MatterService);

  dashboard: MatterDashboardResponse | null = null;

  ngOnInit(): void {
    const matterId = this.route.snapshot.paramMap.get('id');
    if (!matterId) {
      return;
    }

    this.matterService.getMatter(matterId).subscribe((response) => {
      this.dashboard = response;
    });
  }
}
