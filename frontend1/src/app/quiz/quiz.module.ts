import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable, lastValueFrom } from 'rxjs';
import { environment } from '../../environments/environment';

@Injectable({
  providedIn: 'root'
})
export class ApiService {
  private mainBase = environment.apiUrl;
  private aiBase = environment.aiUrl;

  constructor(private http: HttpClient) {}

  // Generic GET request
  get(path: string, params?: any): Observable<any> {
    let httpParams = new HttpParams({ fromObject: params || {} });
    return this.http.get(`${this.mainBase}${path}`, { params: httpParams });
  }

  // Generic POST request
  post(path: string, body: any): Observable<any> {
    return this.http.post(`${this.mainBase}${path}`, body);
  }

  // AI service POST request (returns Observable)
  aiPost(path: string, body: any): Observable<any> {
    return this.http.post(`${this.aiBase}${path}`, body);
  }

  // ✅ Added async wrapper for easier `await` usage in components
  async aiRequest(path: string, body: any): Promise<any> {
    return await lastValueFrom(this.aiPost(path, body));
  }
}
