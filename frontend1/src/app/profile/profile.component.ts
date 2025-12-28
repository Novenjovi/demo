import { Component } from '@angular/core';
import { ApiService } from '../services/api.service';

@Component({
  selector: 'app-profile',
  templateUrl: './profile.component.html',
  styleUrls: ['./profile.component.css']
})
export class ProfileComponent {
  profile: any = null;
  constructor(private api: ApiService){}
  ngOnInit(){ this.api.get('/user/me').subscribe({ next:(r:any)=> this.profile = r, error: ()=>{} }); }
}
