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
        subtitle="A compact litigation dashboard showing the matter core, linked uploads, and confirmed hearings from the MVP workflow."
      />

      <section class="panel">
        <div class="dashboard-head">
          <div>
            <p class="muted-text">{{ dashboard.matter.docket_number || 'No docket number' }}</p>
            <div class="button-row">
              <app-status-badge [label]="dashboard.matter.status" tone="success" />
              <app-status-badge [label]="dashboard.matter.current_stage" tone="warn" />
            </div>
          </div>
          <a class="button-secondary dashboard-link" routerLink="/uploads">Upload another document</a>
        </div>

        <div class="metric-grid">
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

      <div class="panel-grid">
        <section class="panel">
          <p class="panel-kicker">Recent uploads</p>
          <div class="record-list" *ngIf="dashboard.recent_documents.length; else noDocs">
            <article *ngFor="let document of dashboard.recent_documents" class="record-card">
              <strong>{{ document.filename }}</strong>
              <p>{{ document.document_type || 'Legal Document' }}</p>
              <span>{{ document.uploaded_at | date: 'medium' }}</span>
            </article>
          </div>
          <ng-template #noDocs>
            <p class="muted-text">No linked documents yet.</p>
          </ng-template>
        </section>

        <section class="panel">
          <p class="panel-kicker">Hearings</p>
          <div class="record-list" *ngIf="dashboard.hearings.length; else noHearings">
            <article *ngFor="let hearing of dashboard.hearings" class="record-card">
              <strong>{{ hearing.purpose || 'Hearing' }}</strong>
              <p>{{ hearing.hearing_date | date: 'fullDate' }}{{ hearing.hearing_time ? ' · ' + hearing.hearing_time : '' }}</p>
              <span>{{ hearing.confirmation_status }}</span>
            </article>
          </div>
          <ng-template #noHearings>
            <p class="muted-text">No hearings linked yet.</p>
          </ng-template>
        </section>
      </div>
    </section>

    <ng-template #loadingState>
      <section class="page-frame">
        <app-page-header eyebrow="Matter Dashboard" title="Loading matter dashboard..." subtitle="Fetching the latest matter summary from the local API." />
      </section>
    </ng-template>
  `,
  styles: [`
    .dashboard-head {
      display: flex;
      justify-content: space-between;
      gap: 1rem;
      align-items: start;
      margin-bottom: 1rem;
    }

    .dashboard-link {
      text-decoration: none;
      display: inline-flex;
      align-items: center;
    }

    .panel-kicker {
      margin: 0 0 0.75rem;
      text-transform: uppercase;
      letter-spacing: 0.14em;
      font-size: 0.74rem;
      color: var(--accent-deep);
    }

    .record-list {
      display: grid;
      gap: 0.8rem;
    }

    .record-card {
      padding: 1rem;
      border-radius: 18px;
      background: rgba(16, 33, 48, 0.04);
    }

    .record-card strong,
    .record-card p,
    .record-card span {
      display: block;
      margin: 0;
    }

    .record-card p,
    .record-card span {
      margin-top: 0.35rem;
      color: var(--ink-soft);
    }
  `]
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
