import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ApiService } from '../services/api.service';
import { Subscription } from 'rxjs';

interface Question {
  question: string;
  options: string[];
  correct?: string;
}

interface EvaluateResponse {
  result?: string;
  feedback?: string;
}

@Component({
  selector: 'app-quiz',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './quiz.component.html',
    styleUrls: ['./quiz.component.css']

})
export class QuizComponent {
  questions: Question[] = [];
  current = 0;
  selected: string | null = null;
  loading = false;
  topic = 'Algebra';
  feedback = '';
  private subscription?: Subscription;

  constructor(private api: ApiService) {}

  /** ✅ Fetch quiz questions from AI service */
  fetch(): void {
    this.loading = true;
    this.feedback = '';
    this.questions = [];
    this.current = 0;

    this.subscription = this.api.aiRequest<Question[] | Question>('/generate_question', {
      topic: this.topic,
      difficulty_label: 'medium',
      qtype: 'mcq',
      n_variants: 3
    }).subscribe({
      next: (res) => {
        // Normalize API response to always be an array
        this.questions = Array.isArray(res) ? res : [res];
      },
      error: (err) => {
        console.error('❌ Error fetching questions:', err);
        this.feedback = 'Failed to load questions. Please try again.';
      },
      complete: () => {
        this.loading = false;
      }
    });
  }

  /** ✅ Select an answer choice */
  pick(choice: string): void {
    this.selected = choice;
  }

  /** ✅ Submit selected answer */
  submit(): void {
    if (!this.questions[this.current] || this.selected === null) return;

    this.subscription = this.api.aiRequest<EvaluateResponse>('/evaluate_answer', {
      question: this.questions[this.current],
      answer: this.selected
    }).subscribe({
      next: (res) => {
        this.feedback = res?.result || res?.feedback || 'Answer evaluated successfully!';
        this.current++;
        this.selected = null;

        // If all questions completed
        if (this.current >= this.questions.length) {
          this.feedback = '🎉 Quiz complete!';
          this.questions = [];
          this.current = 0;
        }
      },
      error: (err) => {
        console.error('❌ Error evaluating answer:', err);
        this.feedback = 'Error evaluating answer.';
      }
    });
  }

  /** ✅ Skip current question */
  skip(): void {
    this.current++;
    this.selected = null;
    this.feedback = '';

    if (this.current >= this.questions.length) {
      this.questions = [];
      this.current = 0;
    }
  }

  /** ✅ Cleanup subscriptions */
  ngOnDestroy(): void {
    if (this.subscription) this.subscription.unsubscribe();
  }
}
