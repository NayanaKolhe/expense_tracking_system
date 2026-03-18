import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import { map } from 'rxjs/operators';
import { Expense, ExpenseRequest } from '../models/expense.model';
import { EnvironmentService } from '../environment.service';
import { AuthService } from './auth.service';

@Injectable({
  providedIn: 'root'
})
export class ExpenseService {

  constructor(
    private http: HttpClient,
    private envService: EnvironmentService,
    private authService: AuthService
  ) { }

  getExpenses(): Observable<Expense[]> {
    const headers = this.authService.getAuthHeaders();
    return this.http.get<any>(`${this.envService.getApiUrl()}/expenses`, { headers }).pipe(
      map((resp: any) => {
        const expenses = Array.isArray(resp) ? resp : resp?.expenses ?? [];
        return expenses.map((expense: any) => {
          let parsedDate = expense.expense_date ?? expense.date ?? '';
          const normalizedDate = new Date(parsedDate);
          const dateValue = isNaN(normalizedDate.getTime())
            ? new Date().toISOString().split('T')[0]
            : normalizedDate.toISOString().split('T')[0];

          return {
            ...expense,
            amount: Number(expense.amount) || 0,
            notes: expense.notes ?? expense.notes,
            date: dateValue,
          };
        });
      })
    );
  }

  addExpense(expense: ExpenseRequest): Observable<any> {
    const headers = this.authService.getAuthHeaders();
    return this.http.post(`${this.envService.getApiUrl()}/expenses`, expense, { headers });
  }

  updateExpense(id: number, expense: ExpenseRequest): Observable<any> {
    const headers = this.authService.getAuthHeaders();
    return this.http.put(`${this.envService.getApiUrl()}/expenses/${id}`, expense, { headers });
  }

  deleteExpense(id: number): Observable<any> {
    const headers = this.authService.getAuthHeaders();
    return this.http.delete(`${this.envService.getApiUrl()}/expenses/${id}`, { headers });
  }
}
