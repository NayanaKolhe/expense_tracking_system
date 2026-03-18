import { Component, OnInit } from '@angular/core';
import { ExpenseService } from '../../services/expense.service';
import { Expense } from '../../models/expense.model';
import { jsPDF } from 'jspdf';

@Component({
  selector: 'app-report',
  templateUrl: './report.component.html',
  styleUrls: ['./report.component.css']
})
export class ReportComponent implements OnInit {
  expenses: Expense[] = [];
  filtered: Expense[] = [];
  startDate = '';
  endDate = '';
  errorMessage = '';

  constructor(private expenseService: ExpenseService) {}

  ngOnInit() {
    this.loadExpenses();
  }

  loadExpenses() {
    this.expenseService.getExpenses().subscribe({
      next: (data) => {
        this.expenses = data.sort((a, b) =>
          new Date(b.date ?? '').getTime() - new Date(a.date ?? '').getTime()
        );
        this.applyFilter();
      },
      error: () => {
        this.errorMessage = 'Unable to load report data.';
      }
    });
  }

  applyFilter() {
    if (this.startDate && this.endDate && this.startDate >= this.endDate) {
      this.errorMessage = 'Start date must be earlier than end date.';
      return;
    }
    this.errorMessage = '';

    const start = this.startDate ? new Date(`${this.startDate}T00:00:00`) : null;
    const end = this.endDate ? new Date(`${this.endDate}T23:59:59`) : null;

    this.filtered = this.expenses.filter((expense) => {
      if (!expense.date) {
        return false;
      }

      const date = new Date(expense.date);
      if (Number.isNaN(date.getTime())) {
        return false;
      }
      if (start && date < start) {
        return false;
      }
      if (end && date > end) {
        return false;
      }
      return true;
    });
  }

  clearFilter() {
    this.startDate = '';
    this.endDate = '';
    this.errorMessage = '';
    this.applyFilter();
  }

  getTotal() {
    return this.filtered.reduce((sum, expense) => sum + Number(expense.amount || 0), 0);
  }

  printReport() {
    window.print();
  }

  exportPdf() {
    const doc = new jsPDF();
    doc.setFontSize(16);
    doc.text('Expense Report', 14, 20);
    doc.setFontSize(10);
    doc.text(`Date Range: ${this.startDate || 'All'} to ${this.endDate || 'All'}`, 14, 28);

    let y = 36;
    doc.text('Date', 14, y);
    doc.text('Category', 50, y);
    doc.text('Description', 95, y);
    doc.text('Amount', 170, y);
    y += 6;

    this.filtered.forEach((expense) => {
      if (y > 270) {
        doc.addPage();
        y = 20;
      }

      doc.text(expense.date || 'N/A', 14, y);
      doc.text(expense.category || '', 50, y);
      doc.text((expense.notes || '').slice(0, 28), 95, y);
      doc.text((Number(expense.amount) || 0).toFixed(2), 170, y, { align: 'right' });
      y += 7;
    });

    y += 6;
    doc.text(`Total: $${this.getTotal().toFixed(2)}`, 14, y);
    doc.save('expense-report.pdf');
  }
}
