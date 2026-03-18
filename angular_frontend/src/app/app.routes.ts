import { Routes } from '@angular/router';
import { AuthGuard } from './guards/auth.guard';

export const routes: Routes = [
  { path: '', redirectTo: '/login', pathMatch: 'full' },
  { path: 'login', loadChildren: () => import('./pages/login/login.module').then(m => m.LoginModule) },
  { path: 'expenses', loadChildren: () => import('./pages/expenses/expenses.module').then(m => m.ExpensesModule), canActivate: [AuthGuard] },
  { path: '**', redirectTo: '/login' }
];