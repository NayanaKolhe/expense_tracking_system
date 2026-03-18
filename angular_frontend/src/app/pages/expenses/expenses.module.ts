import { NgModule } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule, ReactiveFormsModule } from '@angular/forms';
import { RouterModule, Routes } from '@angular/router';
import { BaseChartDirective } from 'ng2-charts';
import { DashboardComponent } from '../dashboard/dashboard.component';
import { AddExpenseComponent } from '../add-expense/add-expense.component';
import { AnalyticsComponent } from '../analytics/analytics.component';
import { ReportComponent } from '../report/report.component';

const routes: Routes = [
  { path: '', redirectTo: 'dashboard', pathMatch: 'full' },
  { path: 'dashboard', component: DashboardComponent },
  { path: 'add', component: AddExpenseComponent },
  { path: 'analytics', component: AnalyticsComponent },
  { path: 'report', component: ReportComponent }
];

@NgModule({
  declarations: [DashboardComponent, AddExpenseComponent, AnalyticsComponent, ReportComponent],
  imports: [
    CommonModule,
    FormsModule,
    ReactiveFormsModule,
    RouterModule.forChild(routes),
    BaseChartDirective
  ]
})
export class ExpensesModule { }