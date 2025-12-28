import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable } from 'rxjs';
import { environment } from '../../environments/environment';

@Injectable({
  providedIn: 'root'
})
export class ApiService {
  private mainBase = environment.apiUrl;   // e.g. http://localhost:4000/api
  private aiBase = environment.aiUrl;      // e.g. http://localhost:8001

  constructor(private http: HttpClient) {}

  /** ✅ Generic GET request */
  get<T = any>(path: string, params?: Record<string, any>): Observable<T> {
    let httpParams = new HttpParams();
    if (params) {
      Object.keys(params).forEach(key => {
        const val = params[key];
        if (val !== undefined && val !== null) {
          httpParams = httpParams.set(key, val);
        }
      });
    }
    return this.http.get<T>(`${this.mainBase}${path}`, { params: httpParams });
  }

  /** ✅ Generic POST request */
  post<T = any>(path: string, body: any): Observable<T> {
    return this.http.post<T>(`${this.mainBase}${path}`, body);
  }

  /** ✅ AI Service POST request (Observable-based for Angular style) */
  aiPost<T = any>(path: string, body: any): Observable<T> {
    return this.http.post<T>(`${this.aiBase}${path}`, body);
  }

  /** ✅ Alias for AI POST */
  aiRequest<T = any>(path: string, body: any): Observable<T> {
    return this.aiPost<T>(path, body);
  }
}
