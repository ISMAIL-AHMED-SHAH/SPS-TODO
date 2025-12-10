import { NextRequest, NextResponse } from 'next/server';

// List of public routes that don't require authentication
const publicRoutes = ['/', '/signin', '/signup'];

export function middleware(request: NextRequest) {
  // Check if the current route is public
  const isPublicRoute = publicRoutes.some(route => 
    request.nextUrl.pathname === route || 
    request.nextUrl.pathname.startsWith(`${route}/`)
  );

  // Get the auth token from cookies/local storage
  const token = request.cookies.get('auth_token')?.value || 
                typeof window !== 'undefined' ? localStorage.getItem('auth_token') : null;

  // If user is trying to access a protected route without being authenticated
  if (!isPublicRoute && !token) {
    // Redirect to sign in page
    return NextResponse.redirect(new URL('/signin', request.url));
  }

  // If user is authenticated and trying to access sign in/up pages, redirect to tasks
  if (isPublicRoute && token && 
      (request.nextUrl.pathname === '/signin' || request.nextUrl.pathname === '/signup')) {
    return NextResponse.redirect(new URL('/tasks', request.url));
  }

  return NextResponse.next();
}

// Specify which paths the middleware should run for
export const config = {
  matcher: [
    /*
     * Match all request paths except for the ones starting with:
     * - api (API routes)
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico (favicon file)
     */
    '/((?!api|_next/static|_next/image|favicon.ico).*)',
  ],
};