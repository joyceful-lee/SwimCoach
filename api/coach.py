from coach_http import CoachHandler


class handler(CoachHandler):
    def do_GET(self):
        self.send_json(200, {'ok': True, 'service': 'SwimCoach AI'})
