import { Injectable, OnDestroy, Inject, PLATFORM_ID } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { isPlatformBrowser } from '@angular/common';
import { Observable, interval, BehaviorSubject, Subject } from 'rxjs';
import { switchMap, catchError, takeUntil } from 'rxjs/operators';
import { of } from 'rxjs';

@Injectable({
  providedIn: 'root'
})
export class ApiService implements OnDestroy {
  private baseUrl = 'http://127.0.0.1:8000/api';
  private destroy$ = new Subject<void>();
  private isPolling = false;

  // Real-time data subjects for auto-updating
  private realtimeAnalytics$ = new BehaviorSubject<any>(null);
  private alerts$ = new BehaviorSubject<any[]>([]);
  private recentDetections$ = new BehaviorSubject<any[]>([]);

  constructor(
    private http: HttpClient,
    @Inject(PLATFORM_ID) private platformId: Object
  ) {
    console.log('ApiService: Constructor called');
    // Start polling immediately if in browser
    if (typeof window !== 'undefined') {
      console.log('ApiService: Browser detected in constructor, will start polling');
      // Small delay to ensure window is fully ready
      setTimeout(() => {
        this.initializePolling();
      }, 500);
    }
  }

  /**
   * Initialize polling - call this from component after ngOnInit
   */
  public initializePolling(): void {
    if (this.isPolling) {
      console.log('ApiService: Polling already initialized');
      return;
    }

    console.log('ApiService: Initializing polling');

    this.isPolling = true;
    this.startPolling();
  }

  /**
   * Start polling for real-time data using native fetch to avoid Angular injector issues
   */
  private startPolling(): void {
    console.log('startPolling() called');
    console.log('Starting polling with fetch...');

    // Poll realtime analytics every 3 seconds
    setInterval(async () => {
      try {
        console.log('🔄 Fetching analytics...');
        const response = await fetch(`${this.baseUrl}/analytics/realtime`);
        if (response.ok) {
          const data = await response.json();
          console.log('✅ Analytics data received:', data);
          this.realtimeAnalytics$.next(data);
        }
      } catch (error) {
        console.error('❌ Error fetching analytics:', error);
      }
    }, 3000);

    // Poll alerts every 5 seconds
    setInterval(async () => {
      try {
        console.log('🔄 Fetching alerts...');
        const response = await fetch(`${this.baseUrl}/alerts?limit=10`);
        if (response.ok) {
          const data = await response.json();
          console.log('✅ Alerts data received:', data.alerts || data);
          this.alerts$.next(data.alerts || []);
        }
      } catch (error) {
        console.error('❌ Error fetching alerts:', error);
      }
    }, 5000);

    // Poll recent detections every 4 seconds
    setInterval(async () => {
      try {
        console.log('🔄 Fetching detections...');
        const response = await fetch(`${this.baseUrl}/detections?limit=50&hours=1`);
        if (response.ok) {
          const data = await response.json();
          console.log('✅ Detections data received:', data.detections?.length || 0, 'items');
          this.recentDetections$.next(data.detections || []);
        }
      } catch (error) {
        console.error('❌ Error fetching detections:', error);
      }
    }, 4000);
  }

  /**
   * Get observable for real-time analytics
   */
  getRealtimeAnalytics(): Observable<any> {
    return this.realtimeAnalytics$.asObservable();
  }

  /**
   * Get observable for alerts
   */
  getAlerts(): Observable<any[]> {
    return this.alerts$.asObservable();
  }

  /**
   * Get observable for recent detections
   */
  getRecentDetections(): Observable<any[]> {
    return this.recentDetections$.asObservable();
  }

  /**
   * Fetch detections with optional filters
   */
  getDetections(limit: number = 100, hours: number = 24): Observable<any> {
    const params = new HttpParams()
      .set('limit', limit.toString())
      .set('hours', hours.toString());

    return this.http.get<any>(`${this.baseUrl}/detections`, { params })
      .pipe(
        catchError(error => {
          console.error('Error fetching detections', error);
          return of(null);
        })
      );
  }

  /**
   * Fetch hourly analytics for trends
   */
  getHourlyAnalytics(days: number = 7): Observable<any> {
    const params = new HttpParams().set('days', days.toString());

    return this.http.get<any>(`${this.baseUrl}/analytics/hourly`, { params })
      .pipe(
        catchError(error => {
          console.error('Error fetching hourly analytics', error);
          return of(null);
        })
      );
  }

  /**
   * Get system health status
   */
  getHealth(): Observable<any> {
    return this.http.get<any>(`${this.baseUrl}/health`)
      .pipe(
        catchError(error => {
          console.error('Error checking health', error);
          return of({ status: 'error', message: 'Backend unavailable' });
        })
      );
  }

  /**
   * Cleanup on destroy
   */
  ngOnDestroy(): void {
    this.destroy$.next();
    this.destroy$.complete();
  }
}
