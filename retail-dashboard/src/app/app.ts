import { Component, OnInit, OnDestroy, Inject, PLATFORM_ID } from '@angular/core';
import { CommonModule, isPlatformBrowser } from '@angular/common';
import { ApiService } from './services/api';
import { Subject } from 'rxjs';
import { takeUntil } from 'rxjs/operators';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './app.html',
  styleUrls: ['./app.css'],
  providers: [ApiService]
})
export class App implements OnInit, OnDestroy {
  // Real-time metrics
  realtimeAnalytics: any = null;
  recentDetections: any[] = [];
  alerts: any[] = [];
  systemHealth: any = null;

  // Historical data
  hourlyAnalytics: any[] = [];

  // UI state
  isLoading = false;
  errorMessage = '';
  lastUpdateTime: Date | null = null;

  private destroy$ = new Subject<void>();

  constructor(
    private apiService: ApiService,
    @Inject(PLATFORM_ID) private platformId: Object
  ) {}

  ngOnInit(): void {
    console.log('App component: ngOnInit called');
    this.loadInitialData();

    // Always try to initialize polling - the service will check if we're in browser
    setTimeout(() => {
      console.log('App component: Attempting to start auto polling from ngOnInit');
      this.apiService.initializePolling();
      this.subscribeToRealTimeData();
    }, 200);
  }

  /**
   * Load initial data
   */
  private loadInitialData(): void {
    this.isLoading = true;

    // Load hourly analytics for historical view
    this.apiService.getHourlyAnalytics(7)
      .pipe(takeUntil(this.destroy$))
      .subscribe({
        next: (data) => {
          if (data && data.analytics) {
            this.hourlyAnalytics = data.analytics.reverse(); // Chronological order
          }
          this.isLoading = false;
        },
        error: (error) => {
          console.error('Error loading hourly analytics:', error);
          this.errorMessage = 'Failed to load analytics';
          this.isLoading = false;
        }
      });

    // Check system health
    this.apiService.getHealth()
      .pipe(takeUntil(this.destroy$))
      .subscribe({
        next: (data) => {
          this.systemHealth = data;
        },
        error: (error) => {
          console.error('Health check failed:', error);
          this.systemHealth = { status: 'disconnected' };
        }
      });
  }

  /**
   * Subscribe to real-time data updates
   */
  private subscribeToRealTimeData(): void {
    console.log('App: subscribeToRealTimeData called');

    // Subscribe to real-time analytics
    this.apiService.getRealtimeAnalytics()
      .pipe(takeUntil(this.destroy$))
      .subscribe({
        next: (data: any) => {
          console.log('App: Received analytics data:', data);
          if (data) {
            this.realtimeAnalytics = data;
            this.lastUpdateTime = new Date();
            this.errorMessage = '';
            // Set online status if we're getting data
            this.systemHealth = { status: 'healthy' };
            console.log('App: Updated analytics, status is now healthy');
          }
        },
        error: (error: any) => {
          console.error('Error in real-time analytics:', error);
          this.errorMessage = 'Cannot connect to backend API';
          this.systemHealth = { status: 'disconnected' };
        }
      });

    // Subscribe to recent detections
    this.apiService.getRecentDetections()
      .pipe(takeUntil(this.destroy$))
      .subscribe({
        next: (data) => {
          console.log('App: Received detections data, count:', Array.isArray(data) ? data.length : 'invalid');
          if (data && Array.isArray(data)) {
            this.recentDetections = data;
          }
        },
        error: (error) => {
          console.error('Error fetching detections:', error);
        }
      });

    // Subscribe to alerts
    this.apiService.getAlerts()
      .pipe(takeUntil(this.destroy$))
      .subscribe({
        next: (data) => {
          if (Array.isArray(data)) {
            this.alerts = data;
          }
        },
        error: (error) => {
          console.error('Error fetching alerts:', error);
        }
      });
  }

  /**
   * Get congestion level color
   */
  getCongestionColor(level: string): string {
    switch (level?.toLowerCase()) {
      case 'low':
        return 'green';
      case 'moderate':
        return 'orange';
      case 'high':
        return 'red';
      default:
        return 'gray';
    }
  }

  /**
   * Get alert severity icon/color
   */
  getSeverityColor(severity: string): string {
    switch (severity?.toLowerCase()) {
      case 'low':
        return '#ffeb3b';
      case 'medium':
        return '#ff9800';
      case 'high':
        return '#f44336';
      default:
        return '#9e9e9e';
    }
  }

  /**
   * Format timestamp for display
   */
  formatTime(timestamp: string | Date): string {
    if (!timestamp) return '';
    const date = new Date(timestamp);
    return date.toLocaleTimeString();
  }

  /**
   * Test polling manually (for debugging)
   */
  testPolling(): void {
    console.log('Test button clicked - fetching data manually');

    // Test analytics
    fetch('http://127.0.0.1:8000/api/analytics/realtime')
      .then(r => r.json())
      .then(data => {
        console.log('✅ Analytics response:', data);
        this.realtimeAnalytics = data;
        this.systemHealth = { status: 'healthy' };
        this.lastUpdateTime = new Date();
      })
      .catch(err => console.error('❌ Analytics error:', err));

    // Test detections
    fetch('http://127.0.0.1:8000/api/detections?limit=50&hours=1')
      .then(r => r.json())
      .then(data => {
        console.log('✅ Detections response:', data);
        this.recentDetections = data.detections || [];
      })
      .catch(err => console.error('❌ Detections error:', err));

    // Test alerts
    fetch('http://127.0.0.1:8000/api/alerts?limit=10')
      .then(r => r.json())
      .then(data => {
        console.log('✅ Alerts response:', data);
        this.alerts = data.alerts || [];
      })
      .catch(err => console.error('❌ Alerts error:', err));
  }

  /**
   * Cleanup on destroy
   */
  ngOnDestroy(): void {
    this.destroy$.next();
    this.destroy$.complete();
  }
}
