import { Component, OnInit } from '@angular/core';
import { ChartData, ChartOptions } from 'chart.js';
import { ExpenseService } from '../../services/expense.service';
import { Expense } from '../../models/expense.model';

interface CategoryDatum {
  label: string;
  amount: number;
  percentage: number;
  color: string;
}

@Component({
  selector: 'app-analytics',
  templateUrl: './analytics.component.html',
  styleUrls: ['./analytics.component.css']
})
export class AnalyticsComponent implements OnInit {
  expenses: Expense[] = [];
  filteredExpenses: Expense[] = [];
  startDate = '';
  endDate = '';
  errorMessage = '';

  readonly chartColors = ['#d1495b', '#edae49', '#00798c', '#30638e', '#6a994e', '#9c6644', '#5f0f40'];

  // ── Chart.js data ──────────────────────────────────────────────────────────
  doughnutData: ChartData<'doughnut'> = { labels: [], datasets: [{ data: [] }] };
  categoryBarData: ChartData<'bar'>  = { labels: [], datasets: [{ data: [] }] };
  monthlyBarData: ChartData<'bar'>   = { labels: [], datasets: [{ data: [] }] };

  // ── Chart.js options ───────────────────────────────────────────────────────
  readonly doughnutOptions: ChartOptions<'doughnut'> = {
    responsive: true,
    cutout: '62%',
    plugins: {
      legend: { display: false },
      tooltip: {
        callbacks: {
          label: ctx => ` ${ctx.label}:  $${(ctx.raw as number).toFixed(2)}`
        }
      }
    }
  };

  readonly categoryBarOptions: ChartOptions<'bar'> = {
    responsive: true,
    plugins: {
      legend: { display: false },
      tooltip: {
        callbacks: {
          label: ctx => ` $${(ctx.raw as number).toFixed(2)}`
        }
      }
    },
    scales: {
      x: { grid: { display: false } },
      y: {
        grid: { color: 'rgba(0,0,0,0.06)' },
        ticks: { callback: val => `$${val}` }
      }
    }
  };

  readonly monthlyBarOptions: ChartOptions<'bar'> = {
    responsive: true,
    plugins: {
      legend: { display: false },
      tooltip: {
        callbacks: {
          label: ctx => ` $${(ctx.raw as number).toFixed(2)}`
        }
      }
    },
    scales: {
      y: {
        grid: { color: 'rgba(0,0,0,0.06)' },
        ticks: { callback: val => `$${val}` }
      },
      x: { grid: { display: false } }
    }
  };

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
        this.applyDateFilter();
      },
      error: () => {
        this.errorMessage = 'Failed to load analytics data';
      }
    });
  }

  applyDateFilter() {
    if (this.startDate && this.endDate && this.startDate >= this.endDate) {
      this.errorMessage = 'Start date must be earlier than end date.';
      return;
    }
    this.errorMessage = '';

    const start = this.startDate ? new Date(`${this.startDate}T00:00:00`) : null;
    const end   = this.endDate   ? new Date(`${this.endDate}T23:59:59`)   : null;

    this.filteredExpenses = this.expenses.filter(expense => {
      if (!expense.date) return false;
      const d = new Date(expense.date);
      if (Number.isNaN(d.getTime())) return false;
      if (start && d < start) return false;
      if (end   && d > end)   return false;
      return true;
    });

    this.updateCharts();
  }

  // ── Computed helpers ────────────────────────────────────────────────────────
  getCategoryData(): CategoryDatum[] {
    const total = this.getTotalSpent();
    const totals = this.filteredExpenses.reduce((acc, e) => {
      const key = e.category || 'Other';
      acc[key] = (acc[key] || 0) + Number(e.amount || 0);
      return acc;
    }, {} as Record<string, number>);

    return Object.entries(totals)
      .sort(([, a], [, b]) => b - a)
      .map(([label, amount], i) => ({
        label,
        amount,
        percentage: total > 0 ? (amount / total) * 100 : 0,
        color: this.chartColors[i % this.chartColors.length]
      }));
  }

  getTopCategories() {
    return this.getCategoryData().slice(0, 5);
  }

  getTotalSpent(): number {
    return this.filteredExpenses.reduce((sum, e) => sum + Number(e.amount || 0), 0);
  }

  getAverageDaily(): number {
    if (!this.filteredExpenses.length) return 0;
    const days = [...new Set(this.filteredExpenses.map(e => e.date).filter(Boolean))];
    return days.length ? this.getTotalSpent() / days.length : 0;
  }

  getDateRangeLabel(): string {
    if (!this.startDate && !this.endDate) return 'All records';
    return `${this.startDate || 'Start'} to ${this.endDate || 'End'}`;
  }

  // ── Private: build Chart.js datasets ───────────────────────────────────────
  private updateCharts(): void {
    const cat   = this.getCategoryData();
    const month = this.getMonthlyData();

    this.doughnutData = {
      labels: cat.map(d => d.label),
      datasets: [{
        data: cat.map(d => d.amount),
        backgroundColor: cat.map(d => d.color),
        borderColor: '#fff',
        borderWidth: 2,
        hoverOffset: 10
      }]
    };

    this.categoryBarData = {
      labels: cat.map(d => d.label),
      datasets: [{
        label: 'Amount ($)',
        data: cat.map(d => d.amount),
        backgroundColor: cat.map(d => d.color),
        borderRadius: 6,
        borderSkipped: false
      }]
    };

    this.monthlyBarData = {
      labels: month.map(d => d.label),
      datasets: [{
        label: 'Amount ($)',
        data: month.map(d => d.amount),
        backgroundColor: month.map((_, i) => this.chartColors[i % this.chartColors.length]),
        borderRadius: 6,
        borderSkipped: false
      }]
    };
  }

  private getMonthlyData(): { label: string; amount: number }[] {
    const totals = this.filteredExpenses.reduce((acc, e) => {
      if (!e.date) return acc;
      const label = new Date(e.date).toLocaleDateString('en-US', { month: 'short', year: 'numeric' });
      acc[label] = (acc[label] || 0) + Number(e.amount || 0);
      return acc;
    }, {} as Record<string, number>);

    return Object.entries(totals).map(([label, amount]) => ({ label, amount }));
  }
}
