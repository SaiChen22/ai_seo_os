# Offline validation of the requested repository skills, without executing their contents.
require 'yaml'

Dir.chdir(__dir__)
names = %w[in-your-own-words reframe create-verification-skill bro sharpen correct no-prose
           grilling to-spec to-tickets improve-codebase-architecture tdd handoff retro]
paths = Dir.glob('skills/**/SKILL.md')
names.each do |name|
  path = "skills/#{name}/SKILL.md"
  header = File.read(path).match(/\A---\n(.*?)\n---\n/m)
  abort "Missing front matter in #{path}" unless header
  meta = YAML.safe_load(header[1])
  abort "Invalid skill #{name}" unless meta['name'] == name &&
    meta['description'].is_a?(String) && meta['description'].strip.length.between?(1, 1024)
  ui = YAML.safe_load(File.read("skills/#{name}/agents/openai.yaml"))
  abort "Invalid UI for #{name}" unless %w[display_name short_description].all? do |key|
    !ui.fetch('interface').fetch(key).strip.empty?
  end
  implicit = ui.fetch('policy', {}).fetch('allow_implicit_invocation', true)
  abort "Invocation mismatch for #{name}" unless implicit == %w[grilling tdd].include?(name)
end
ids = paths.map { |path| YAML.safe_load(File.read(path).split(/^---$/, 3)[1]).fetch('name') }
abort 'Duplicate skill name' unless ids.uniq == ids
Dir.glob('**/*.md').each do |path|
  File.read(path).gsub(/^```.*?^```$/m, "").scan(/\]\(([^)]+)\)/).flatten.each do |target|
    next if target.start_with?('https://', 'http://', '#')
    file = File.expand_path(target.split('#').first, File.dirname(path))
    abort "Broken reference #{path} -> #{target}" unless File.exist?(file) &&
      File.realpath(file).start_with?(File.realpath('.') + '/')
  end
end
puts "#{names.size} requested skills verified, #{ids.size} unique project skills. Local references resolve."
