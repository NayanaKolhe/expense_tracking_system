import { Injectable } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';
import { Observable, BehaviorSubject } from 'rxjs';
import { tap } from 'rxjs/operators';
import { User, LoginRequest, RegisterRequest, AuthResponse } from '../types';
import { EnvironmentService } from '../environment.service';

@Injectable({
  providedIn: 'root'
})
export class AuthService {
  private currentUserSubject = new BehaviorSubject<User | null>(null);
  private token: string | null = null;
  private authStateSubject = new BehaviorSubject<boolean>(false);
  public isAuthenticated$ = this.authStateSubject.asObservable();

  constructor(
    private http: HttpClient,
    private envService: EnvironmentService
  ) {
    const storedToken = localStorage.getItem('auth_token');
    if (storedToken) {
      this.token = storedToken;
      this.authStateSubject.next(true);
    }
  }

  login(credentials: LoginRequest): Observable<AuthResponse> {
    return this.http.post<AuthResponse>(`${this.envService.getApiUrl()}/login`, credentials)
      .pipe(
        tap(response => {
          this.token = response.token;
          this.currentUserSubject.next(response.user);
          localStorage.setItem('auth_token', response.token);
          this.authStateSubject.next(true);
        })
      );
  }

  register(userData: RegisterRequest): Observable<any> {
    return this.http.post(`${this.envService.getApiUrl()}/register`, userData);
  }

  logout(): void {
    this.token = null;
    this.currentUserSubject.next(null);
    localStorage.removeItem('auth_token');
    this.authStateSubject.next(false);
  }

  getToken(): string | null {
    return this.token;
  }

  getAuthHeaders(): HttpHeaders {
    const token = this.getToken();
    return new HttpHeaders({
      'Authorization': token ? `Bearer ${token}` : ''
    });
  }

  isAuthenticated(): boolean {
    return this.token !== null;
  }
}
