/**
 * Accessibility utilities for frontend/src/utils/accessibility.ts
 * Helper functions to implement WCAG accessibility features
 */

/**
 * Focus trap utility to keep keyboard navigation within a specific element
 * Useful for modal dialogs and dropdown menus
 */
export class FocusTrap {
  private element: HTMLElement;
  private focusableElements: HTMLElement[];
  private firstFocusableElement: HTMLElement;
  private lastFocusableElement: HTMLElement;
  private onKeyDown: (event: KeyboardEvent) => void;

  constructor(element: HTMLElement) {
    this.element = element;
    this.focusableElements = this.getFocusableElements();
    this.firstFocusableElement = this.focusableElements[0];
    this.lastFocusableElement = this.focusableElements[this.focusableElements.length - 1];

    this.onKeyDown = this.handleKeyDown.bind(this);
    this.init();
  }

  private init() {
    // Initially focus the first element
    if (this.firstFocusableElement) {
      this.firstFocusableElement.focus();
    }

    // Add event listener for tab key
    document.addEventListener('keydown', this.onKeyDown);
  }

  private getFocusableElements(): HTMLElement[] {
    // Find all focusable elements within the container
    const focusableSelectors = [
      'button',
      '[href]',
      'input',
      'select',
      'textarea',
      '[tabindex]:not([tabindex="-1"])',
      '[contenteditable]'
    ].join(', ');

    return Array.from(
      this.element.querySelectorAll<HTMLElement>(focusableSelectors)
    ).filter(el => !el.hasAttribute('disabled') && el.offsetParent !== null);
  }

  private handleKeyDown(event: KeyboardEvent) {
    if (event.key !== 'Tab') return;

    // If only one focusable element, prevent tabbing away
    if (this.focusableElements.length === 1) {
      event.preventDefault();
      return;
    }

    if (event.shiftKey) {
      // Shift + Tab
      if (document.activeElement === this.firstFocusableElement) {
        event.preventDefault();
        this.lastFocusableElement.focus();
      }
    } else {
      // Tab
      if (document.activeElement === this.lastFocusableElement) {
        event.preventDefault();
        this.firstFocusableElement.focus();
      }
    }
  }

  public destroy() {
    document.removeEventListener('keydown', this.onKeyDown);
  }
}

/**
 * Screen reader announcement utility
 * Provides non-visual feedback to screen reader users
 */
export class Announcer {
  private static instance: Announcer;
  private announcerElement: HTMLDivElement;

  private constructor() {
    this.announcerElement = this.createAnnouncer();
    document.body.appendChild(this.announcerElement);
  }

  private createAnnouncer(): HTMLDivElement {
    const element = document.createElement('div');
    element.setAttribute('aria-live', 'polite');
    element.setAttribute('aria-atomic', 'true');
    element.style.position = 'absolute';
    element.style.left = '-10000px';
    element.style.top = 'auto';
    element.style.width = '1px';
    element.style.height = '1px';
    element.style.overflow = 'hidden';
    return element;
  }

  public static getInstance(): Announcer {
    if (!Announcer.instance) {
      Announcer.instance = new Announcer();
    }
    return Announcer.instance;
  }

  public announce(message: string, priority: 'polite' | 'assertive' = 'polite') {
    // Clear previous announcements
    this.announcerElement.textContent = '';

    // Set new announcement
    setTimeout(() => {
      this.announcerElement.textContent = message;
    }, 100);
  }
}

/**
 * ARIA attributes helper
 */
export class AriaUtils {
  /**
   * Generates unique IDs for labeling elements
   */
  public static generateId(prefix: string = 'a11y'): string {
    return `${prefix}-${Date.now()}-${Math.floor(Math.random() * 10000)}`;
  }

  /**
   * Sets up proper labeling between elements
   */
  public static labelElement(target: HTMLElement, label: HTMLElement): void {
    const id = this.generateId('label');
    target.id = id;
    label.setAttribute('for', id);
  }

  /**
   * Manages aria-expanded attribute for collapsible elements
   */
  public static toggleExpanded(element: HTMLElement, expanded: boolean): void {
    element.setAttribute('aria-expanded', expanded.toString());
  }

  /**
   * Handles skip link functionality for keyboard users
   */
  public static setupSkipLink(skipLinkId: string, targetSelector: string): void {
    const skipLink = document.getElementById(skipLinkId);
    if (!skipLink) return;

    skipLink.addEventListener('focus', () => {
      (skipLink as HTMLElement).style.top = 'auto';
      (skipLink as HTMLElement).style.left = 'auto';
    });

    skipLink.addEventListener('blur', () => {
      (skipLink as HTMLElement).style.top = '-10000px';
      (skipLink as HTMLElement).style.left = '-10000px';
    });

    skipLink.addEventListener('click', (e) => {
      e.preventDefault();
      const target = document.querySelector(targetSelector) as HTMLElement;
      if (target) {
        target.focus();
        if (target.getAttribute('tabindex') === null) {
          target.setAttribute('tabindex', '-1');
        }
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });
  }
}

/**
 * Color contrast utility for WCAG AA compliance
 */
export class ColorContrast {
  /**
   * Calculates the luminance of a color
   */
  private static getLuminance(r: number, g: number, b: number): number {
    const a = [r, g, b].map(v => {
      v /= 255;
      return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * a[0] + 0.7152 * a[1] + 0.0722 * a[2];
  }

  /**
   * Calculates the contrast ratio between two colors
   */
  public static getContrastRatio(color1: string, color2: string): number {
    const rgb1 = this.hexToRgb(color1);
    const rgb2 = this.hexToRgb(color2);

    if (!rgb1 || !rgb2) return 0;

    const lum1 = this.getLuminance(rgb1.r, rgb1.g, rgb1.b);
    const lum2 = this.getLuminance(rgb2.r, rgb2.g, rgb2.b);

    const brightest = Math.max(lum1, lum2);
    const darkest = Math.min(lum1, lum2);

    return (brightest + 0.05) / (darkest + 0.05);
  }

  /**
   * Converts hex color to RGB
   */
  private static hexToRgb(hex: string): { r: number; g: number; b: number } | null {
    const result = /^#?([a-f\d]{2})([a-f\d]{2})([a-f\d]{2})$/i.exec(hex);
    return result ? {
      r: parseInt(result[1], 16),
      g: parseInt(result[2], 16),
      b: parseInt(result[3], 16)
    } : null;
  }

  /**
   * Checks if the contrast ratio meets WCAG AA standards
   */
  public static meetsAAStandard(color1: string, color2: string, size: 'normal' | 'large' = 'normal'): boolean {
    const ratio = this.getContrastRatio(color1, color2);

    if (size === 'large') {
      // For large text (18pt bold or 24pt regular), minimum ratio is 3:1
      return ratio >= 3;
    } else {
      // For normal text, minimum ratio is 4.5:1
      return ratio >= 4.5;
    }
  }
}

/**
 * Keyboard navigation utilities
 */
export class KeyboardNavigation {
  /**
   * Sets up arrow key navigation for list-like components
   */
  public static setupArrowNavigation(container: HTMLElement, selector: string): void {
    const items = Array.from(container.querySelectorAll<HTMLElement>(selector));

    container.addEventListener('keydown', (event) => {
      if (!['ArrowUp', 'ArrowDown', 'Home', 'End'].includes(event.key)) return;

      const current = document.activeElement as HTMLElement;
      const currentIndex = items.indexOf(current);

      let nextIndex = currentIndex;

      switch (event.key) {
        case 'ArrowDown':
          nextIndex = (currentIndex + 1) % items.length;
          break;
        case 'ArrowUp':
          nextIndex = (currentIndex - 1 + items.length) % items.length;
          break;
        case 'Home':
          nextIndex = 0;
          break;
        case 'End':
          nextIndex = items.length - 1;
          break;
      }

      if (nextIndex !== currentIndex) {
        event.preventDefault();
        items[nextIndex].focus();
      }
    });
  }

  /**
   * Checks if an element is focusable
   */
  public static isFocusable(element: HTMLElement): boolean {
    if (element.tabIndex < 0 || element.disabled) return false;

    // Check if element is visible
    if (element.offsetParent === null) return false;

    // Check if element is one of the focusable types
    const focusableSelectors = [
      'input:not([type="hidden"]):not([disabled])',
      'select:not([disabled])',
      'textarea:not([disabled])',
      'button:not([disabled])',
      '[href]',
      '[tabindex]:not([tabindex="-1"])',
      '[contenteditable="true"]'
    ].join(', ');

    return element.matches(focusableSelectors);
  }
}