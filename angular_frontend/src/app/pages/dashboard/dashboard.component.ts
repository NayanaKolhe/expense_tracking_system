import { Component, OnInit } from '@angular/core';
import { FormBuilder, FormGroup, Validators } from '@angular/forms';
import { Router } from '@angular/router';
import { ExpenseService } from '../../services/expense.service';
import { Expense } from '../../models/expense.model';

@Component({
  selector: 'app-dashboard',
  templateUrl: './dashboard.component.html',
  styleUrls: ['./dashboard.component.css']
})
export class DashboardComponent implements OnInit {
  expenses: Expense[] = [];
  errorMessage = '';
  isEditPopupOpen = false;
  editingExpense: Expense | null = null;
  editForm: FormGroup;

  constructor(
    private expenseService: ExpenseService,
    private router: Router,
    private fb: FormBuilder
  ) {
    this.editForm = this.fb.group({
      amount: ['', [Validators.required, Validators.min(0.01)]],
      category: ['', [Validators.required]],
      notes: ['', [Validators.required]],
      date: ['', [Validators.required]]
    });
  }

  ngOnInit() {
    this.loadExpenses();
  }

  loadExpenses() {
    this.expenseService.getExpenses().subscribe({
      next: (data) => {
        this.expenses = data.sort((a, b) =>
          new Date(b.date ?? '').getTime() - new Date(a.date ?? '').getTime()
        );
      },
      error: () => {
        this.errorMessage = 'Failed to load expenses.';
      }
    });
  }

  trackByExpenseId(index: number, expense: Expense): number | undefined {
    return expense.id;
  }

  getTotalSpent(): number {
    return this.expenses.reduce((sum, expense) => sum + Number(expense.amount || 0), 0);
  }

  onAddExpense() {
    this.router.navigate(['/expenses/add']);
  }

  openEditPopup(expense: Expense) {
    this.editingExpense = expense;
    this.isEditPopupOpen = true;
    this.editForm.patchValue({
      amount: expense.amount,
      category: expense.category,
      notes: expense.notes,
      date: expense.date
    });
  }

  closeEditPopup() {
    this.isEditPopupOpen = false;
    this.editingExpense = null;
    this.editForm.reset();
  }

  saveEdit() {
    if (!this.editingExpense || !this.editingExpense.id) {
      return;
    }
    if (this.editForm.invalid) {
      this.errorMessage = 'Please complete all fields.';
      return;
    }
    const updated = this.editForm.value;
    this.expenseService.updateExpense(this.editingExpense.id, {
      amount: Number(updated.amount),
      category: updated.category,
      notes: updated.notes,
      date: updated.date
    }).subscribe({
      next: () => {
        this.closeEditPopup();
        this.loadExpenses();
      },
      error: () => {
        this.errorMessage = 'Failed to update expense.';
      }
    });
  }

  deleteExpense(expense: Expense) {
    if (expense.id && confirm('Delete this expense?')) {
      this.expenseService.deleteExpense(expense.id).subscribe({
        next: () => {
          this.loadExpenses();
        },
        error: () => {
          this.errorMessage = 'Delete failed.';
        }
      });
    }
  }
}
