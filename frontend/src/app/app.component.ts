import { Component } from '@angular/core';

@Component({
  selector: 'app-root',
  template: `
    <main class="container">
      <router-outlet></router-outlet>
    </main>
  `,
  styles: [`.container{padding:20px}`]
})
export class AppComponent {}
