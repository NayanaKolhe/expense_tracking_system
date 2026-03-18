export interface Expense {
  id?: number;
  amount: number;
  category: string;
  date?: string;
  expense_date?: string;
  notes?: string;
  user_id?: number;
}

export interface ExpenseRequest {
  amount: number;
  category: string;
  notes: string;
  date: string;
}
