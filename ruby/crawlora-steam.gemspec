require_relative "lib/crawlora/steam/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-steam"
  spec.version = Crawlora::Steam::VERSION
  spec.summary = "Steam API client for Crawlora (28 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Steam API. Access store catalogue, app details, reviews, charts, community guides, and achievements. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=steam-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-steam", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-steam/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
