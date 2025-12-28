import { Component } from '@angular/core';
import { ApiService } from '../services/api.service';

@Component({
  selector: 'app-leaderboard',
  templateUrl: './leaderboard.component.html',
  styleUrls: ['./leaderboard.component.css']
})
export class LeaderboardComponent {
  players: any[] = [];
  constructor(private api: ApiService){}
  ngOnInit(){ this.api.get('/leaderboard').subscribe({next:(r:any)=> this.players = r || [], error: ()=>{}}); }

}
