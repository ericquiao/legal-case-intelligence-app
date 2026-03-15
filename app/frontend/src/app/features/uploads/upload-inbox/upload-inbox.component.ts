import { CommonModule, DatePipe } from '@angular/common';
import { Component, inject } from '@angular/core';
import { Router, RouterLink } from '@angular/router';

import { MatterService } from '../../../core/services/matter.service';
import { UploadService } from '../../../core/services/upload.service';
import { PageHeaderComponent } from '../../../shared/components/page-header/page-header.component';
import { MatterDashboardResponse, MatterListItem, UploadReviewResponse } from '../../../shared/types/api.models';

@Component({
  selector: 'app-upload-inbox',
  standalone: true,
  imports: [CommonModule, DatePipe, RouterLink, PageHeaderComponent],
  template: `
    <section class="page-frame">
      <app-page-header
        eyebrow="Upload Workflow"
        title="Upload a Legal Document to Begin"
        subtitle="The system will analyze the document, suggest the matter, and detect hearings."
      />

      <section class="grid gap-6 xl:grid-cols-[minmax(0,1.75fr)_360px]">
        <div class="grid gap-6">
          <section class="panel bg-white">
            <div class="mb-6 flex flex-wrap items-start justify-between gap-4">
              <div class="max-w-2xl">
                <p class="text-xs font-medium uppercase tracking-[0.28em] text-slate-500">Assistant-style intake</p>
                <h3 class="mt-3 text-2xl font-semibold tracking-tight text-slate-900">Start the document review workflow</h3>
                <p class="mt-3 text-sm leading-7 text-slate-600">
                  For the strongest local demo, try filenames like <strong>hearing-notice.pdf</strong>,
                  <strong>new-hsac-notice.pdf</strong>, or <strong>labor-position-paper.pdf</strong>.
                </p>
              </div>

              <div class="rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-600 shadow-sm">
                <p class="font-medium text-slate-900">Current mode</p>
                <p class="mt-1">Deterministic OCR and extraction simulation</p>
              </div>
            </div>

            <label
              class="group block rounded-xl border-2 border-dashed border-slate-300 bg-slate-50 p-8 text-center transition hover:border-slate-400 hover:bg-white"
              for="file-input"
            >
              <input id="file-input" type="file" class="hidden" (change)="onFileSelected($event)" />
              <div class="mx-auto flex h-16 w-16 items-center justify-center rounded-2xl bg-white shadow-sm ring-1 ring-slate-200">
                <svg class="h-8 w-8 text-slate-700" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                  <path d="M12 4v10" />
                  <path d="m7 9 5-5 5 5" />
                  <path d="M5 20h14" />
                </svg>
              </div>
              <h4 class="mt-6 text-xl font-semibold text-slate-900">Drag and drop a legal document or choose a file.</h4>
              <p class="mt-2 text-sm text-slate-600">
                {{ selectedFile?.name || 'PDFs and mock legal notices work best for this demonstration.' }}
              </p>
            </label>

            <div class="mt-6 flex flex-wrap items-center gap-3">
              <button class="upload-button" type="button" (click)="submitUpload()" [disabled]="!selectedFile || isSubmitting">
                {{ isSubmitting ? 'Processing upload...' : 'Upload and analyze' }}
              </button>
              <p class="text-sm text-slate-500">The interface will route you into extraction review immediately after processing.</p>
            </div>

            <p class="mt-4 text-sm text-rose-600" *ngIf="errorMessage">{{ errorMessage }}</p>
          </section>

          <section class="grid gap-6 lg:grid-cols-[minmax(0,1fr)_minmax(0,1fr)]">
            <section class="panel">
              <div class="flex items-center justify-between gap-3">
                <div>
                  <p class="text-xs font-medium uppercase tracking-[0.28em] text-slate-500">Quick brief</p>
                  <h3 class="mt-2 text-lg font-medium text-slate-900">What this upload flow does</h3>
                </div>
                <span class="rounded-full border border-slate-200 bg-slate-50 px-3 py-1 text-xs font-medium text-slate-600">MOCK phase</span>
              </div>

              <div class="mt-5 grid gap-3">
                <div class="rounded-xl bg-slate-50 p-4">
                  <p class="text-sm font-medium text-slate-900">1. Analyze</p>
                  <p class="mt-1 text-sm text-slate-600">Generate deterministic OCR text and structured extraction output.</p>
                </div>
                <div class="rounded-xl bg-slate-50 p-4">
                  <p class="text-sm font-medium text-slate-900">2. Suggest</p>
                  <p class="mt-1 text-sm text-slate-600">Match the upload against an existing matter using docket and title cues.</p>
                </div>
                <div class="rounded-xl bg-slate-50 p-4">
                  <p class="text-sm font-medium text-slate-900">3. Confirm</p>
                  <p class="mt-1 text-sm text-slate-600">Review hearing detection, then land on the matter dashboard.</p>
                </div>
              </div>
            </section>

            <section class="panel">
              <div class="flex items-center justify-between gap-3">
                <div>
                  <p class="text-xs font-medium uppercase tracking-[0.28em] text-slate-500">Matter quick access</p>
                  <h3 class="mt-2 text-lg font-medium text-slate-900">Example matters</h3>
                </div>
                <a routerLink="/matters" class="text-sm font-medium text-slate-700 transition hover:text-slate-950">View registry</a>
              </div>

              <div class="mt-5 grid gap-4">
                <article *ngFor="let matter of featuredMatters" class="rounded-xl border border-slate-200 bg-slate-50 p-4 shadow-sm">
                  <div class="flex items-start justify-between gap-3">
                    <div>
                      <h4 class="text-base font-medium text-slate-900">{{ matter.case_title }}</h4>
                      <p class="mt-1 text-sm text-slate-600">{{ matter.docket_number || 'No docket number' }}</p>
                    </div>
                    <span class="rounded-full bg-white px-3 py-1 text-xs font-medium text-slate-600 ring-1 ring-slate-200">
                      {{ matter.current_stage }}
                    </span>
                  </div>
                  <p class="mt-4 text-sm text-slate-600">
                    Next hearing:
                    <span class="font-medium text-slate-800">{{ nextHearingLabel(matter.id) }}</span>
                  </p>
                </article>
              </div>
            </section>
          </section>
        </div>

        <aside class="grid gap-6">
          <section class="panel">
            <div class="flex items-center justify-between gap-3">
              <div>
                <p class="text-xs font-medium uppercase tracking-[0.28em] text-slate-500">Recent activity</p>
                <h3 class="mt-2 text-lg font-medium text-slate-900">Recent uploads</h3>
              </div>
              <span class="rounded-full bg-slate-50 px-3 py-1 text-xs font-medium text-slate-600 ring-1 ring-slate-200">Local</span>
            </div>

            <div class="mt-5 grid gap-3" *ngIf="activityItems.length; else emptyState">
              <article *ngFor="let item of activityItems" class="rounded-xl border border-slate-200 bg-slate-50 p-4">
                <div class="flex items-start justify-between gap-3">
                  <div>
                    <p class="text-sm font-medium text-slate-900">{{ item.filename }}</p>
                    <p class="mt-1 text-xs uppercase tracking-[0.22em] text-slate-500">{{ item.status }}</p>
                  </div>
                  <span class="rounded-full bg-white px-2.5 py-1 text-xs text-slate-500 ring-1 ring-slate-200">Processed</span>
                </div>
                <p class="mt-3 text-sm text-slate-500">{{ item.timestamp | date: 'medium' }}</p>
              </article>
            </div>

            <ng-template #emptyState>
              <div class="mt-5 rounded-xl border border-dashed border-slate-300 bg-slate-50 p-5">
                <p class="text-sm text-slate-600">No uploads in this browser session yet. Run one upload to populate the workflow.</p>
              </div>
            </ng-template>
          </section>

          <section class="panel">
            <p class="text-xs font-medium uppercase tracking-[0.28em] text-slate-500">Operator notes</p>
            <div class="mt-4 grid gap-3 text-sm text-slate-600">
              <p class="rounded-xl bg-slate-50 p-4">Keep the backend running locally on 127.0.0.1:8000 while reviewing the UI.</p>
              <p class="rounded-xl bg-slate-50 p-4">This layout is intentionally calm and documentation-friendly for a law-office context.</p>
            </div>
          </section>
        </aside>
      </section>
    </section>
  `,
  styles: [``]
})
export class UploadInboxComponent {
  private readonly matterService = inject(MatterService);
  private readonly uploadService = inject(UploadService);
  private readonly router = inject(Router);

  selectedFile: File | null = null;
  isSubmitting = false;
  errorMessage = '';
  lastReview: UploadReviewResponse | null = null;
  featuredMatters: MatterListItem[] = [];
  matterDashboards: Record<number, MatterDashboardResponse> = {};

  constructor() {
    this.matterService.listMatters().subscribe((response) => {
      this.featuredMatters = response.items.slice(0, 3);
      for (const matter of this.featuredMatters) {
        this.matterService.getMatter(String(matter.id)).subscribe((dashboard) => {
          this.matterDashboards[matter.id] = dashboard;
        });
      }
    });
  }

  get activityItems(): Array<{ filename: string; status: string; timestamp: string }> {
    return this.lastReview
      ? [
          {
            filename: this.lastReview.document.original_filename,
            status: this.lastReview.extraction.document_type || 'Legal Document',
            timestamp: this.lastReview.document.created_at
          }
        ]
      : [];
  }

  onFileSelected(event: Event): void {
    const input = event.target as HTMLInputElement;
    this.selectedFile = input.files?.item(0) ?? null;
    this.errorMessage = '';
  }

  submitUpload(): void {
    if (!this.selectedFile || this.isSubmitting) {
      return;
    }
    this.isSubmitting = true;
    this.uploadService.uploadDocument(this.selectedFile).subscribe({
      next: (response) => {
        this.lastReview = response;
        this.isSubmitting = false;
        this.router.navigate(['/uploads', response.document.id, 'review']);
      },
      error: () => {
        this.errorMessage = 'The upload could not be processed. Make sure the backend is running locally.';
        this.isSubmitting = false;
      }
    });
  }

  nextHearingLabel(matterId: number): string {
    const hearing = this.matterDashboards[matterId]?.hearings?.[0];
    if (!hearing) {
      return 'No hearing on file';
    }
    return `${hearing.hearing_date}${hearing.hearing_time ? ' at ' + hearing.hearing_time.slice(0, 5) : ''}`;
  }
}
