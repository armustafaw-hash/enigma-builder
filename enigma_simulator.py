class Rotor:
    def __init__(self, wiring, notch, name=""):
        self.wiring = wiring
        self.notch = notch
        self.position = 0
        self.name = name

    def set_position(self, char):
        self.position = ord(char.upper()) - 65

    def step(self):
        at_notch = chr(self.position + 65) == self.notch
        self.position = (self.position + 1) % 26
        return at_notch

    def encode_forward(self, char):
        offset = self.position
        idx = (ord(char) - 65 + offset) % 26
        res = self.wiring[idx]
        return chr((ord(res) - 65 - offset) % 26 + 65)

    def encode_backward(self, char):
        offset = self.position
        idx = (ord(char) - 65 + offset) % 26
        res = chr(self.wiring.index(chr(idx + 65)) + 65)
        return chr((ord(res) - 65 - offset) % 26 + 65)

class Enigma:
    def __init__(self, rotors, reflector_wiring, plugboard_pairs):
        self.rotors = rotors
        self.reflector = reflector_wiring
        self.plugboard = self._setup_plugboard(plugboard_pairs)

    def _setup_plugboard(self, pairs):
        pb = {}
        for a, b in pairs:
            pb[a.upper()] = b.upper()
            pb[b.upper()] = a.upper()
        return pb

    def encrypt_char(self, c):
        if not c.isalpha():
            return c
        c = c.upper()

        step_middle = self.rotors[2].step()
        if step_middle:
            step_left = self.rotors[1].step()
            if step_left:
                self.rotors[0].step()

        c = self.plugboard.get(c, c)

        for r in reversed(self.rotors):
            c = r.encode_forward(c)

        c = self.reflector[ord(c) - 65]

        for r in self.rotors:
            c = r.encode_backward(c)

        c = self.plugboard.get(c, c)
        return c

    def process_text(self, text):
        return "".join([self.encrypt_char(c) for c in text])


def main():
    print("="*40)
    print("   مرحباً بك في محاكي آلة إنيجما")
    print("="*40)
    
    # الإعدادات الثابتة للآلة
    REFLECTOR_B = "YRUHQSLDPXNGOKMIEBFZCWVJAT"
    PLUGBOARD = [('A', 'B'), ('S', 'D'), ('E', 'F')]

    while True:
        print("\nالخيارات المتاحة:")
        print("1. تشفير نص (Encrypt)")
        print("2. فك تشفير نص (Decrypt)")
        print("3. الخروج من البرنامج")
        
        choice = input("\nماذا تريد أن تفعل؟ (أدخل الرقم): ")
        
        if choice == '3':
            print("تم إغلاق البرنامج. إلى اللقاء!")
            break
            
        if choice not in ['1', '2']:
            print("خيار غير صحيح، الرجاء إدخال 1 أو 2 أو 3.")
            continue

        text = input("أدخل النص (بالأحرف الإنجليزية فقط): ")

        # نقوم بإنشاء الآلة والدوارات من جديد في كل مرة 
        # لضمان بدء الدوارات من نفس النقطة (A-B-C) سواء في التشفير أو فك التشفير
        enigma = Enigma(
            rotors=[
                Rotor(wiring="EKMFLGDQVZNTOWYHXUSPAIBRCJ", notch="Q", name="I"),
                Rotor(wiring="AJDKSIRUXBLHWTMCQGZNPYFVOE", notch="E", name="II"),
                Rotor(wiring="BDFHJLCPRTXVZNYEIWGAKMUSQO", notch="V", name="III")
            ], 
            reflector_wiring=REFLECTOR_B, 
            plugboard_pairs=PLUGBOARD
        )
        
        # ضبط مفتاح التشفير الافتراضي
        enigma.rotors[0].set_position('A')
        enigma.rotors[1].set_position('B')
        enigma.rotors[2].set_position('C')

        result = enigma.process_text(text)

        print("-" * 40)
        if choice == '1':
            print(f"النص المشفر: {result}")
        elif choice == '2':
            print(f"النص بعد فك التشفير: {result}")
        print("-" * 40)

# تشغيل البرنامج
if __name__ == "__main__":
    main()
