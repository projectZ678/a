import curses
import time
from threading import Thread

class BotnetUI:
    """
    A lightweight ASCII UI that shows the number of proxies, targets,
    and the current number of running attack threads.
    The UI refreshes every 2 seconds while the botnet is running.
    """

    def __init__(self, stdscr, get_stats_callback):
        """
        :param stdscr: The curses screen object.
        :param get_stats_callback: A callable that returns a tuple
                                   (proxies_count, targets_count, running_attacks).
        """
        self.stdscr = stdscr
        self.get_stats = get_stats_callback
        self.running = True

    def draw(self):
        """Draw the UI header and status line."""
        self.stdscr.clear()
        self.stdscr.border()
        self.stdscr.addstr(1, 2, "Botnet Monitor", curses.A_BOLD | curses.A_UNDERLINE)

        proxies, targets, attacks = self.get_stats()

        status = f" Proxies : {proxies} | Targets : {targets} | Running : {attacks} "
        self.stdscr.addstr(3, 2, status, curses.A_BOLD)

        self.stdscr.addstr(5, 2, "Press 'q' to quit.")
        self.stdscr.refresh()

    def run(self, refresh_interval=2):
        """Run the UI in a loop until the user presses 'q'."""
        while self.running:
            self.draw()
            # Check for user input
            key = self.stdscr.getch()
            if key == ord('q'):
                self.running = False
            time.sleep(refresh_interval)