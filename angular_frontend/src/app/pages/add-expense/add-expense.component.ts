import { Component } from '@angular/core';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';
import { Router } from '@angular/router';
import { ExpenseService } from '../../services/expense.service';
import { ExpenseRequest } from '../../models/expense.model';

@Component({
  selector: 'app-add-expense',
  templateUrl: './add-expense.component.html',
  styleUrls: ['./add-expense.component.css']
})
export class AddExpenseComponent {
  expenseForm: FormGroup;
  errorMessage = '';
  successMessage = '';

  constructor(
    private fb: FormBuilder,
    private expenseService: ExpenseService,
    private router: Router
  ) {
    this.expenseForm = this.fb.group({
      amount: ['', [Validators.required, Validators.min(0.01)]],
      category: ['', [Validators.required]],
      notes: ['', [Validators.required]],
      date: [new Date().toISOString().split('T')[0], [Validators.required]]
    });
  }

  onSubmit() {
    if (this.expenseForm.valid) {
      const expense: ExpenseRequest = {
        ...this.expenseForm.value
      };
      this.expenseService.addExpense(expense).subscribe({
        next: () => {
          this.successMessage = 'Expense added successfully!';
          this.errorMessage = '';
          this.expenseForm.reset({
            amount: '',
            category: '',
            notes: '',
            date: new Date().toISOString().split('T')[0]
          });
          setTimeout(() => this.router.navigate(['/expenses/dashboard']), 500);
        },
        error: (err) => {
          this.errorMessage = err.error?.notes || 'Failed to add expense';
          this.successMessage = '';
        }
      });
    }
  }

  onBack() {
    this.router.navigate(['/expenses/dashboard']);
  }
}
