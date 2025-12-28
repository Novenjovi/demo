import { Component } from '@angular/core';
import { firstValueFrom } from 'rxjs';
import { ApiService } from '../services/api.service';
import { Router } from '@angular/router';

interface LoginResponse {
  token?: string;
  message?: string;
}
@Component({
  selector: 'app-login',
  templateUrl: './login.component.html',
  styleUrls: ['./login.component.css']
})
export class LoginComponent {
  email = '';
  password = '';
  error = '';

  constructor(private api: ApiService, private router: Router) {}

  ngOnInit(): void {
    const token = localStorage.getItem('jwt');
    if (token) this.router.navigate(['/dashboard']);
  }

  async submit(): Promise<void> {
    this.error = '';
    try {
      const res: LoginResponse = await firstValueFrom(
        this.api.post('/auth/login', { email: this.email, password: this.password })
      );

      if (res?.token) {
        localStorage.setItem('jwt', res.token);
        this.router.navigate(['/dashboard']);
      } else {
        this.error = res?.message || 'Invalid credentials. Please try again.';
      }
    } catch (err) {
      console.error('Login error:', err);
      this.error = 'An unexpected error occurred. Please try again later.';
    }
  }
}


