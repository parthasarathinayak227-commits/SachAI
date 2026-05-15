import 'package:flutter/material.dart';

void main() {
  runApp(const SachAIApp());
}

class SachAIApp extends StatelessWidget {
  const SachAIApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'SatyCheck (SachAI)',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(
          seedColor: Colors.blue,
          brightness: Brightness.light,
        ),
        useMaterial3: true,
      ),
      darkTheme: ThemeData(
        colorScheme: ColorScheme.fromSeed(
          seedColor: Colors.blue,
          brightness: Brightness.dark,
        ),
        useMaterial3: true,
      ),
      themeMode: ThemeMode.system,
      home: const HomePage(),
      debugShowCheckedModeBanner: false,
    );
  }
}

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  final TextEditingController _controller = TextEditingController();
  bool _isChecking = false;
  Map<String, dynamic>? _result;

  Future<void> _checkMessage() async {
    if (_controller.text.trim().isEmpty) return;

    setState(() {
      _isChecking = true;
      _result = null;
    });

    // Simulate Network Call to FastAPI
    await Future.delayed(const Duration(seconds: 2));

    final text = _controller.text.toLowerCase();
    Map<String, dynamic> res = {
      "classification": "NEEDS MORE EVIDENCE",
      "explanation": "We could not verify this claim with high confidence.",
      "color": Colors.grey,
      "icon": Icons.info_outline,
    };

    if (text.contains("covid") && text.contains("hot water")) {
      res = {
        "classification": "FAKE",
        "explanation": "This claim is FALSE. No scientific evidence supports the claim that hot water cures COVID-19.",
        "color": Colors.redAccent,
        "icon": Icons.cancel_outlined,
      };
    } else if (text.contains("bank") && text.contains("otp")) {
      res = {
        "classification": "MISLEADING",
        "explanation": "The claim about a bank account verification scam has been reported by users. Never share your OTP.",
        "color": Colors.orangeAccent,
        "icon": Icons.warning_amber_rounded,
      };
    }

    if (mounted) {
      setState(() {
        _isChecking = false;
        _result = res;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('SatyCheck (SachAI)', style: TextStyle(fontWeight: FontWeight.bold)),
        centerTitle: true,
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.all(24.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.stretch,
          children: [
            const Text(
              'Verify Any Message',
              textAlign: TextAlign.center,
              style: TextStyle(fontSize: 28, fontWeight: FontWeight.w900, color: Colors.blueAccent),
            ),
            const SizedBox(height: 8),
            const Text(
              'Paste a forwarded message, image, or link to see if it’s true.',
              textAlign: TextAlign.center,
              style: TextStyle(fontSize: 16, color: Colors.grey),
            ),
            const SizedBox(height: 32),
            TextField(
              controller: _controller,
              maxLines: 5,
              decoration: InputDecoration(
                hintText: "Paste message here (e.g. 'drinking hot water cures COVID')",
                border: OutlineInputBorder(borderRadius: BorderRadius.circular(16)),
                filled: true,
              ),
            ),
            const SizedBox(height: 24),
            ElevatedButton(
              onPressed: _isChecking ? null : _checkMessage,
              style: ElevatedButton.styleFrom(
                padding: const EdgeInsets.symmetric(vertical: 20),
                backgroundColor: Colors.blueAccent,
                foregroundColor: Colors.white,
                shape: RoundedRectangleBorder(borderRadius: BorderRadius.circular(16)),
                elevation: 4,
              ),
              child: _isChecking 
                  ? const CircularProgressIndicator(color: Colors.white)
                  : const Text('Check Message', style: TextStyle(fontSize: 20, fontWeight: FontWeight.bold)),
            ),
            if (_result == null && !_isChecking) ...[
              const SizedBox(height: 32),
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceEvenly,
                children: [
                  _buildActionIcon(Icons.image, "Image"),
                  _buildActionIcon(Icons.mic, "Voice"),
                  _buildActionIcon(Icons.link, "Link"),
                ],
              )
            ],
            if (_result != null) ...[
              const SizedBox(height: 32),
              Container(
                padding: const EdgeInsets.all(24),
                decoration: BoxDecoration(
                  color: (_result!['color'] as Color).withOpacity(0.1),
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: _result!['color'], width: 2),
                ),
                child: Column(
                  children: [
                    Row(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        Icon(_result!['icon'], color: _result!['color'], size: 40),
                        const SizedBox(width: 12),
                        Text(
                          _result!['classification'],
                          style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold, color: _result!['color']),
                        ),
                      ],
                    ),
                    const SizedBox(height: 16),
                    Text(
                      _result!['explanation'],
                      style: const TextStyle(fontSize: 18, fontWeight: FontWeight.w500),
                      textAlign: TextAlign.center,
                    ),
                  ],
                ),
              )
            ]
          ],
        ),
      ),
    );
  }

  Widget _buildActionIcon(IconData icon, String label) {
    return Column(
      children: [
        CircleAvatar(
          radius: 32,
          backgroundColor: Colors.blue.withOpacity(0.1),
          child: Icon(icon, size: 32, color: Colors.blueGrey),
        ),
        const SizedBox(height: 8),
        Text(label, style: const TextStyle(fontWeight: FontWeight.bold)),
      ],
    );
  }
}
