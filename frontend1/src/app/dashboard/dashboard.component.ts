import { Component } from '@angular/core';
import { ApiService } from '../services/api.service';

@Component({
  selector: 'app-dashboard',
  templateUrl: './dashboard.component.html',
  styleUrls: ['./dashboard.component.css']
})
export class DashboardComponent {
  summary: any = null;
  questions: any[] = [];
  constructor(private api: ApiService){}
  ngOnInit(){
    this.api.get('/user/summary').subscribe({ next: (r:any)=> this.summary = r, error: ()=>{} });
    this.api.get('/questions/latest').subscribe({ next: (r:any)=> this.questions = r || [], error: ()=>{} });
  }
}
