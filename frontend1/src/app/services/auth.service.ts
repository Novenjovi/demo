import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';
import { tap } from 'rxjs/operators';

@Injectable({providedIn:'root'})
export class AuthService {
  apiBase = (window as any).__env?.VITE_API_URL || 'http://localhost:4000/api';
  constructor(private http: HttpClient, private router: Router) {}
  login(email: string, password: string){
    return this.http.post(this.apiBase + '/auth/login', {email, password}).pipe(tap((res:any)=>{ if(res?.token) localStorage.setItem('jwt', res.token); }));
  }
  signup(payload:any){ return this.http.post(this.apiBase + '/auth/signup', payload); }
  logout(){ localStorage.removeItem('jwt'); this.router.navigate(['/login']); }
  me(){ return this.http.get(this.apiBase + '/me'); }
  isAuthenticated(){ return !!localStorage.getItem('jwt'); }
}