import { NgModule } from '@angular/core';
import { BrowserModule } from '@angular/platform-browser';
import { HttpClientModule } from '@angular/common/http';
import { RouterModule, Routes } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';

// Components
import { AppComponent } from './app.component';
import { ProfileComponent } from './profile/profile.component';
import { NavBarComponent } from './nav-bar/nav-bar.component';
import { AnalyticsComponent } from './analytics/analytics.component';
import { DashboardComponent } from './dashboard/dashboard.component';
import { LeaderboardComponent } from './leaderboard/leaderboard.component';
import { LoginComponent } from './login/login.component';
import { SignupComponent } from './signup/signup.component';
import { appRoutes } from './app.routes';
import { MainLayoutComponent } from './layouts/main-layout/main-layout.component';
import { AuthLayoutComponent } from './layouts/auth-layout/auth-layout.component';
// ✅ Routes
// const routes: Routes = [
//   { path: 'profile', component: ProfileComponent },
//   { path: '**', redirectTo: '' } // fallback route
// ];

@NgModule({
  declarations: [
    AppComponent,
    ProfileComponent,
    NavBarComponent,
    AnalyticsComponent,
    DashboardComponent,
    LeaderboardComponent,
    LoginComponent,
    SignupComponent,
    MainLayoutComponent,
    AuthLayoutComponent
  ],
  imports: [
    BrowserModule,
    CommonModule,       // For *ngIf, *ngFor
    HttpClientModule,
    FormsModule,        // For [(ngModel)]
    RouterModule.forRoot(appRoutes)  // ✅ Enable routing here
  ],
  providers: [],
  bootstrap: [AppComponent]
})
export class AppModule {}
