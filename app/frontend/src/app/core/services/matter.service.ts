import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

import { ApiService } from './api.service';
import {
  MatterDashboardResponse,
  MatterListResponse
} from '../../shared/types/api.models';

@Injectable({ providedIn: 'root' })
export class MatterService {
  private readonly http = inject(HttpClient);
  private readonly api = inject(ApiService);

  listMatters(query = ''): Observable<MatterListResponse> {
    const suffix = query ? `?q=${encodeURIComponent(query)}` : '';
    return this.http.get<MatterListResponse>(`${this.api.baseUrl}/matters${suffix}`);
  }

  getMatter(matterId: string): Observable<MatterDashboardResponse> {
    return this.http.get<MatterDashboardResponse>(`${this.api.baseUrl}/matters/${matterId}`);
  }
}
