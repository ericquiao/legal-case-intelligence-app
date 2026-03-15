import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

import { ApiService } from './api.service';

@Injectable({ providedIn: 'root' })
export class HearingService {
  private readonly http = inject(HttpClient);
  private readonly api = inject(ApiService);

  confirmHearing(payload: Record<string, unknown>): Observable<{ id: number; matter_id: number }> {
    return this.http.post<{ id: number; matter_id: number }>(`${this.api.baseUrl}/hearings/confirm`, payload);
  }
}
