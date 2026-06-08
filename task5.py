class NewsPublisher:
    def __init__(self):
        self._subscribers = []
        self._latest_news = None

    def attach(self, subscriber):
        if subscriber not in self._subscribers:
            self._subscribers.append(subscriber)

    def detach(self, subscriber):
        if subscriber in self._subscribers:
            self._subscribers.remove(subscriber)

    def notify(self):
        for subscriber in self._subscribers:
            subscriber.update(self._latest_news)

    def add_news(self, news):
        self._latest_news = news
        self.notify()

class Subscriber:
    def update(self, news):
        pass

class EmailSubscriber(Subscriber):
    def update(self, news):
        print(f"[Email] Отримано новину: {news}")

class SMSSubscriber(Subscriber):
    def update(self, news):
        print(f"[SMS] Отримано новину: {news}")

class PushSubscriber(Subscriber):
    def update(self, news):
        print(f"[Push] Отримано новину: {news}")

def main():
    publisher = NewsPublisher()

    email_sub = EmailSubscriber()
    sms_sub = SMSSubscriber()
    push_sub = PushSubscriber()

    publisher.attach(email_sub)
    publisher.attach(sms_sub)

    print("--- Публікація першої новини ---")
    publisher.add_news("Вийшла нова версія Python 3.12!")

    print("\n--- Додавання нового підписника (Push) без зміни існуючого коду ---")
    publisher.attach(push_sub)
    publisher.add_news("Реліз Django 5.0!")

if __name__ == "__main__":
    main()