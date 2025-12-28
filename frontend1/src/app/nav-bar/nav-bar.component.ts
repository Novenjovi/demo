import { Component } from '@angular/core';
import { Router } from '@angular/router';

@Component({
  selector: 'app-nav-bar',
  templateUrl: './nav-bar.component.html',
  styleUrls: ['./nav-bar.component.css']
})
export class NavBarComponent {
constructor(private router:Router){}
signout(){
const tokenKey ='jwt';
const token =localStorage.getItem(tokenKey);
if(token){
localStorage.removeItem(tokenKey);
}
sessionStorage.clear();
this.router.navigate(['/login'])
}
}
