import { Component } from '@angular/core';
import { ApiService } from '../quiz.module';

@Component({
  selector: 'app-quiz-panel',
  templateUrl: './quiz-panel.component.html',
  styleUrls: ['./quiz-panel.component.css']
})
export class QuizPanelComponent {
 question: any = null;
  selected: number | null = null;
  constructor(private api: ApiService){}
  ngOnInit(){ this.api.get('/quiz/next').subscribe({ next:(r:any)=> this.question = r, error: ()=>{} }); }
  submit(){
    if(this.selected===null){ alert('Select an option'); return; }
    this.api.post('/quiz/answer', { qid: this.question.id, answer: this.selected }).subscribe({ next: ()=> alert('Submitted'), error: ()=> alert('Submit failed') });
  }
}
