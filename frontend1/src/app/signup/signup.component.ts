import { Component } from '@angular/core';
import { firstValueFrom } from 'rxjs';
import { ApiService } from '../services/api.service';
import { Router } from '@angular/router';
interface SignupResponse {
  token?: string;
  message?: string;
}

@Component({
  selector: 'app-signup',
  templateUrl: './signup.component.html',
  styleUrls: ['./signup.component.css']
})
export class SignupComponent {
name = '';
  email = '';
  password = '';
  error = '';

  constructor(private api: ApiService, private router: Router) {}

  ngOnInit(): void {
    const token = localStorage.getItem('jwt');
    if (token) {
      this.router.navigate(['/dashboard']);
    }
  }

  async submit(): Promise<void> {
    this.error = '';
    try {
      const res: SignupResponse = await firstValueFrom(
        this.api.post('/auth/register', { name: this.name, email: this.email, password: this.password })
      );

      if (res?.token) {
        localStorage.setItem('jwt', res.token);
        this.router.navigate(['/dashboard']);
      } else {
        this.error = res?.message || 'Signup failed. Please try again.';
      }
    } catch (err) {
      console.error('Signup error:', err);
      this.error = 'An unexpected error occurred. Please try again later.';
    }
  }
}
